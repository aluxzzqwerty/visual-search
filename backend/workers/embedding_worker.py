from celery import Celery

celery = Celery(
    'worker',
    broker='redis://redis:6379/0'
)

@celery.task
def generate_embedding(image_path):
    print(f'Generating embedding for {image_path}')