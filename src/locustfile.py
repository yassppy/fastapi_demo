from locust import HttpUser, task, between

class CustomerUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def get_customers(self):
        self.client.get("/customers/1")
