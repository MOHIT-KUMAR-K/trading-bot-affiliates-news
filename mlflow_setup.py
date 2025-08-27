# Example MLflow usage
from utils.logging_utils import init_mlflow
mlflow = init_mlflow('affiliate_news_demo')
with mlflow.start_run(run_name='demo'):
    mlflow.log_param('example_param', 1)
    mlflow.log_metric('example_metric', 0.5)
print('Logged demo run to MLflow (local server must be running)') 
