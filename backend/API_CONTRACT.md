# Backend API Contract

## 1. Scope

This document describes the contract currently provided by the backend; the implementation is the source of truth (`backend/app/api/routes/predictions.py:60-88`, `backend/app/schemas/prediction.py:6-25`). FastAPI's OpenAPI JSON and Swagger UI are available at `/openapi.json` and `/docs`; both returned HTTP 200 in a local HTTP check.

## 2. Origin

The backend does not configure CORS (a search for `cors|allow_origins` in `backend/app` returned no matches). Browser clients must call the API on the page's origin. A reverse proxy must forward `/api/predict` and, if needed, `/health` unchanged; it must preserve the multipart `Content-Type` including its `boundary`, and allow a request body of at least `MAX_UPLOAD_BYTES + 1 MiB` (`backend/app/core/config.py:7-8,85-86`; see `backend/README.md` for configuration). No proxy configuration is prescribed here.

## 3. Health

`GET /health` returns HTTP 200 with `{"status":"ok"}` (`backend/app/api/routes/predictions.py:60-63`; verified by HTTP).

## 4. Prediction request

`POST /api/predict` requires `multipart/form-data` with one file part named `file` (`backend/app/api/routes/predictions.py:66-80`). The bytes must decode as an image with Pillow and pass the configured size and pixel limits (`backend/app/api/routes/predictions.py:22-57`). JSON or base64 request bodies are not supported: the tested JSON request `{"image":"data:image/jpeg;base64,AAAA"}` returned HTTP 422 with `{"detail":"Request is missing required fields or is malformed."}`.

When using browser `FormData`, do not set the `Content-Type` header yourself; let the browser add the multipart boundary. A request with `Content-Type: multipart/form-data` and no boundary returned HTTP 400 with `{"detail":"Missing boundary in multipart."}` in a local HTTP check.

## 5. Successful response

HTTP 200 has this shape (`backend/app/schemas/prediction.py:6-17`):

| Field | Meaning |
| --- | --- |
| `filename` | The filename sent by the client (`backend/app/api/routes/predictions.py:88`). |
| `predictions` | List of prediction objects. |
| `predictions[].label` | Class label. The current class file lists `cardboard`, `glass`, `metal`, `paper`, `plastic`, `trash` (`artifacts/resnet18_v2_classes.json:1-8`). |
| `predictions[].confidence` | Softmax probability as a float in `[0, 1]`, not a percentage (`backend/app/services/classifier.py:144-153`). Multiply by 100 only for percentage display. |

Predictions are sorted by decreasing confidence. The first item is the top prediction. `MODEL_TOP_K` defaults to `3`, is capped by the number of configured classes, and only the returned top-K probabilities are included, so their sum can be less than `1` (`backend/app/core/config.py:19,37-45,55`; `backend/app/services/classifier.py:146-153`).

Example response (also in `backend/README.md`):

```json
{"filename": "Cardboard_115.jpg", "predictions": [{"label": "cardboard", "confidence": 0.9999860525131226}, {"label": "glass", "confidence": 6.912132903380552e-06}, {"label": "plastic", "confidence": 6.756355105608236e-06}]}
```

The live response for `Cardboard_115.jpg` in `datasets/split_v2/test/cardboard/` has the same values; the server writes small numbers as `e-6` where this example shows `e-06`, which is equivalent JSON.

## 6. Errors

Error responses use `{"detail":"..."}` (`backend/app/main.py:37-53,56-64`; `backend/app/schemas/prediction.py:20-25`).

| Status | `detail` | When |
| --- | --- | --- |
| 400 | `Uploaded file is empty.` | The `file` part contains no bytes (`backend/app/api/routes/predictions.py:24-25`). |
| 400 | `Uploaded file is not a valid image.` | Pillow cannot decode the uploaded bytes (`backend/app/api/routes/predictions.py:28-57`). |
| 400 | `Missing boundary in multipart.` | The multipart `Content-Type` has no boundary parameter (observed in a local HTTP check). |
| 413 | `Image exceeds the upload size limit.` | The image file exceeds `MAX_UPLOAD_BYTES` (`backend/app/api/routes/predictions.py:26-27`). |
| 413 | `Image dimensions exceed the supported limits.` | Image dimensions exceed a width, height, or total-pixel limit (`backend/app/api/routes/predictions.py:31-48`). |
| 413 | `Request body exceeds the total upload size limit.` | The complete request body exceeds the configured body limit (`backend/app/core/middleware.py:22-36,57-70`). |
| 422 | `Request is missing required fields or is malformed.` | The required `file` field is missing or request parsing/validation fails (`backend/app/main.py:49-53`). |
| 404 | `Not Found` | Unknown path; observed with `GET /nope`. |
| 405 | `Method Not Allowed` | Unsupported method; observed with `GET /api/predict`. |
| 500 | `Internal server error.` | Unexpected server exception (`backend/app/main.py:56-64`). |
| 503 | `Prediction is unavailable: the model is not loaded.` | Defensive internal state if prediction runs without a loaded model (`backend/app/services/classifier.py:134-135`; mapped by `backend/app/api/routes/predictions.py:84-88`). |

Clients must handle every 5xx status, including 503, through the same general server-error path. See `backend/tests/test_api.py:81-134,203-215` for the size, 503, and 500 test cases.

## 7. Limits

By default, an image file may be at most `10 MiB` (`MAX_UPLOAD_BYTES`); decoded images may be at most `10,000` pixels wide, `10,000` pixels high, and `25,000,000` pixels total (`backend/app/core/config.py:7-11,73-86`). The entire request body may be at most `MAX_UPLOAD_BYTES + 1 MiB` (`backend/app/core/config.py:7-8,85-86`). These values are configurable as described in `backend/README.md`.

## 8. Image processing

The inference pipeline converts to RGB, resizes to `256`, center-crops to `224`, converts to a tensor, then normalizes with mean `[0.485, 0.456, 0.406]` and standard deviation `[0.229, 0.224, 0.225]` (`backend/app/services/classifier.py:119-128,140-148`). The backend does not apply `exif_transpose`; EXIF rotation metadata does not change the pixel orientation seen by the model (`backend/app/services/classifier.py:140-142`; `backend/README.md`). Client-side resize or compression can change predictions; the size of that effect has not been measured.

## 9. Model confidence note

`confidence` is the model's softmax probability, not a guarantee that the label is correct (`backend/app/services/classifier.py:144-153`). During backend integration testing, a small local sample of 35 test images (including only 10 `trash` images) had 33/35 top-1 predictions matching the folder label; two `trash` images were predicted as `metal`, one with confidence `0.994`. This sample is too small to establish accuracy. Source: observed during backend integration testing, small local sample; official accuracy should be reported by the AI team.

## 10. Client requirements (MUST)

- Send one multipart file field named `file`; read `predictions[0].label` and `predictions[0].confidence`, not `class`.
- Treat only HTTP 200 as success. Show an error for every other status, blocked request, or timeout. Never invent a classification result when a request fails (no preset or random result).
- Handle an unknown label explicitly; do not silently map it to `trash`.
- Show a suitable message for 400 (invalid or empty image), 413 (image too large), and 422 (client request error). Handle all 5xx responses as a general server error, with no special 503 path.

## 11. Contract changes

Changes to response field names, status codes or `detail` strings, the label set or class order, or the file request format are breaking changes. The teams must agree on them and update this document before release.

## 12. Examples

Successful request with `curl.exe` (run locally; response body shown above):

```console
curl.exe -sS -i -F "file=@datasets\split_v2\test\cardboard\Cardboard_115.jpg" http://127.0.0.1:8000/api/predict
```

Error request with `curl.exe` (run locally; sends README text as a non-image file):

```console
curl.exe -sS -i -F "file=@backend\README.md;filename=not-image.jpg;type=image/jpeg" http://127.0.0.1:8000/api/predict
```

Browser example (illustrative, not executed in this repository):

```javascript
const formData = new FormData();
formData.append("file", imageFile);
const response = await fetch("/api/predict", { method: "POST", body: formData });
if (!response.ok) throw new Error(`Prediction failed (${response.status})`);
const result = await response.json();
const { label, confidence } = result.predictions[0];
```
