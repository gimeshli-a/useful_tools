from locust import HttpUser, task, between, events
import logging
import random


def on_start(self):
    """
    Called when a Locust user starts.
    Performs login to the admin panel.
    """
    self.client.post("/admin/", {
        "username": "admin_NHfCECOC",
        "password": "aZM85CWGfp2MTipD6j"
    })

@task
def test_admin_panel(self):
    """Tests access to the admin panel."""
    with self.client.get("/admin/", catch_response=True) as response:
        if response.status_code != 200:
            response.failure("No access to admin panel")

# Logging configuration
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

MAX_ERRORS_THRESHOLD = 20
error_count = 0

@events.request.add_listener
def on_request(request_type, name, response_time, response_length, exception, **kwargs):
    global error_count
    if exception:
        error_count += 1
        logger.error(f"Error during request ({name}): {exception}")
        if error_count >= MAX_ERRORS_THRESHOLD:
            logger.critical(f"Error threshold reached ({MAX_ERRORS_THRESHOLD}). Continuing test for debugging.")
            # Test termination is temporarily disabled
            # raise SystemExit(f"Too many errors ({MAX_ERRORS_THRESHOLD}). Terminating.")

class NewGenUser(HttpUser):
    wait_time = between(3, 8)

    @task(3)
    def visit_homepage(self):
        """Visits the homepage and checks the response status."""
        with self.client.get("/", name="Homepage", catch_response=True) as response:
            if response.status_code == 200:
                logger.info("Homepage loaded successfully")
            else:
                logger.error(f"Error loading homepage: {response.status_code}")
                response.failure(f"Response code: {response.status_code}")

    @task(2)
    def visit_about_page(self):
        """Visits the 'About' page and checks the response status."""
        with self.client.get("/about", name="About Us", catch_response=True) as response:
            if response.status_code == 200:
                logger.info("'About Us' page loaded successfully")
            else:
                logger.error(f"Error loading 'About Us' page: {response.status_code}")
                response.failure(f"Response code: {response.status_code}")

    @task(1)
    def visit_services(self):
        """Visits the 'Services' page and checks the response status."""
        with self.client.get("/services", name="Services", catch_response=True) as response:
            if response.status_code == 200:
                logger.info("'Services' page loaded successfully")
            else:
                logger.error(f"Error loading 'Services' page: {response.status_code}")
                response.failure(f"Response code: {response.status_code}")

    @task(1)
    def visit_contacts(self):
        """Visits the 'Contacts' page and checks the response status."""
        with self.client.get("/contacts", name="Contacts", catch_response=True) as response:
            if response.status_code == 200:
                logger.info("'Contacts' page loaded successfully")
            else:
                logger.error(f"Error loading 'Contacts' page: {response.status_code}")
                response.failure(f"Response code: {response.status_code}")

    @task(1)
    def visit_misc_page(self):
        """Visits a random miscellaneous page."""
        pages = ["/blog", "/careers", "/case-studies"]
        random_page = random.choice(pages)

        with self.client.get(random_page, name=f"Random Page ({random_page})", catch_response=True) as response:
            if response.status_code == 200:
                logger.info(f"Page {random_page} loaded successfully")
            elif response.status_code == 404:
                logger.warning(f"Page {random_page} not found (404)")
                response.success()
            else:
                logger.error(f"Error loading page {random_page}: {response.status_code}")
                response.failure(f"Response code: {response.status_code}")