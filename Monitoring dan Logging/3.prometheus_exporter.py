"""
prometheus_exporter.py — Prometheus Metrics Exporter
Embedded in inference.py, exposes custom metrics for monitoring.

Metrics exposed via /metrics endpoint:
  - inference_request_total (Counter): Total inference requests by endpoint & status
  - inference_request_duration_seconds (Histogram): Request processing time
  - inference_prediction_class_total (Counter): Prediction count per class
  - model_memory_usage_bytes (Gauge): Model file size in memory
  - inference_errors_total (Counter): Error count by error type
"""

from prometheus_client import Counter, Histogram, Gauge, Info

# Metric 1: Total inference requests
INFERENCE_REQUEST_TOTAL = Counter(
    "inference_request_total",
    "Total number of inference requests",
    ["endpoint", "status"],
)

# Metric 2: Inference request duration
INFERENCE_REQUEST_DURATION = Histogram(
    "inference_request_duration_seconds",
    "Time spent processing inference request",
    ["endpoint"],
    buckets=[0.001, 0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0],
)

# Metric 3: Prediction class distribution
INFERENCE_PREDICTION_CLASS = Counter(
    "inference_prediction_class_total",
    "Count of predictions per class",
    ["predicted_class"],
)

# Metric 4: Model memory usage
MODEL_MEMORY_USAGE = Gauge(
    "model_memory_usage_bytes",
    "Approximate memory usage of the loaded model",
)

# Metric 5: Inference errors
INFERENCE_ERRORS_TOTAL = Counter(
    "inference_errors_total",
    "Total number of inference errors",
    ["error_type"],
)

# Info metric
MODEL_INFO = Info("model", "Information about the loaded model")
