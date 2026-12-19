import mlflow

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("week01-hello")

with mlflow.start_run(run_name="first-run"):
    mlflow.log_param("learning_rate", 0.01)
    mlflow.log_metric("accuracy", 0.95)

print("logged to MLflow")