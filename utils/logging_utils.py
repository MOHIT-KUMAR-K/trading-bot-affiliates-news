import mlflow
def init_mlflow(experiment_name='affiliate_news'):
    mlflow.set_experiment(experiment_name)
    return mlflow
