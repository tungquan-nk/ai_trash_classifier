import http from 'node:http'
import https from 'node:https'
import path from 'node:path'
import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { defineConfig, type Plugin, type ProxyOptions } from 'vite'

const backendTarget = process.env.VITE_BACKEND_TARGET ?? 'http://127.0.0.1:8000'

const backendProxy: Record<string, ProxyOptions> = {
  '/api': {
    target: backendTarget,
    changeOrigin: true,
  },
  '/health': {
    target: backendTarget,
    changeOrigin: true,
  },
}

/**
 * Forward POST /api/predict with Expect: 100-continue so FastAPI's early 413 rejection
 * (> MAX_REQUEST_BYTES) returns HTTP 413 cleanly to the browser instead of triggering
 * an ECONNRESET / 502 from http-proxy while piping the oversized body.
 */
function predictUploadProxyPlugin(target: string): Plugin {
  const targetUrl = new URL(target)
  const transport = targetUrl.protocol === 'https:' ? https : http

  const attachMiddleware = (middlewares: {
    use: (
      handler: (
        req: http.IncomingMessage,
        res: http.ServerResponse,
        next: (err?: unknown) => void,
      ) => void,
    ) => void
  }) => {
    middlewares.use((req, res, next) => {
      const pathname = req.url?.split('?')[0]
      if (req.method !== 'POST' || pathname !== '/api/predict') {
        next()
        return
      }

      const contentLength = Number(req.headers['content-length'] ?? 0)
      const useExpectContinue = Number.isFinite(contentLength) && contentLength > 0
      const headers: http.OutgoingHttpHeaders = {
        ...req.headers,
        host: targetUrl.host,
      }
      if (useExpectContinue) {
        headers.expect = '100-continue'
      }

      let piped = false
      let settled = false
      const pipeBody = () => {
        if (piped || settled) return
        piped = true
        req.pipe(upstreamReq)
      }

      const upstreamReq = transport.request(
        {
          protocol: targetUrl.protocol,
          hostname: targetUrl.hostname,
          port: targetUrl.port || (targetUrl.protocol === 'https:' ? 443 : 80),
          method: req.method,
          path: req.url,
          headers,
        },
        (upstreamRes) => {
          clearTimeout(continueTimer)
          const status = upstreamRes.statusCode ?? 502

          // If upstream rejected before reading the body, drain the client upload cleanly
          // before finishing the response so the browser receives the 413 JSON instead of a TCP reset.
          if (!piped && !req.complete) {
            const chunks: Buffer[] = []
            upstreamRes.on('data', (chunk: Buffer) => chunks.push(chunk))
            upstreamRes.on('end', () => {
              const payload = Buffer.concat(chunks)
              const finish = () => {
                if (settled || res.writableEnded) return
                settled = true
                res.writeHead(status, upstreamRes.headers)
                res.end(payload)
              }
              if (req.complete) {
                finish()
              } else {
                req.once('end', finish)
                req.once('close', finish)
                req.resume()
              }
            })
            return
          }

          settled = true
          res.writeHead(status, upstreamRes.headers)
          upstreamRes.pipe(res)
        },
      )

      const continueTimer = setTimeout(() => {
        pipeBody()
      }, 200)

      upstreamReq.on('continue', () => {
        clearTimeout(continueTimer)
        pipeBody()
      })

      upstreamReq.on('error', () => {
        clearTimeout(continueTimer)
        if (settled || res.headersSent) return
        settled = true
        res.writeHead(502, { 'content-type': 'application/json' })
        res.end(JSON.stringify({ detail: 'Unable to reach prediction backend.' }))
      })

      res.on('close', () => {
        if (!res.writableFinished) {
          clearTimeout(continueTimer)
          upstreamReq.destroy()
        }
      })

      if (useExpectContinue) {
        upstreamReq.flushHeaders()
      } else {
        clearTimeout(continueTimer)
        pipeBody()
      }
    })
  }

  return {
    name: 'ecosort-predict-upload-proxy',
    configureServer(server) {
      attachMiddleware(server.middlewares)
    },
    configurePreviewServer(server) {
      attachMiddleware(server.middlewares)
    },
  }
}

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss(), predictUploadProxyPlugin(backendTarget)],
  resolve: {
    alias: {
      '@': path.resolve(import.meta.dirname, './src'),
    },
  },
  server: {
    port: 5173,
    proxy: backendProxy,
  },
  preview: {
    proxy: backendProxy,
  },
})
