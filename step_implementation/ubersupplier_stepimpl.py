from pages.uber_pages.uber_page import uberpage
from config.config_reader import ConfigReader
from utilities import client
from utilities.json_reader import JsonReader
from utilities.test_data_generator import generate_vehicle_name
from pages.uber_pages.uber_verification import UberVerification



class Ubersuppimpl():

    def launch_application(self, client):
        client.driver.get(
            ConfigReader.get_uber_supplier_url()
        )







    def uber_page_email(self, client):

        uber_page_email_enter = uberpage(client.driver)
        uber_page_email_enter.uber_page(
            ConfigReader.get_uber_email()
        )

    # def uber_page_email(self, client, username):
    #     uber_page_email_enter = uberpage(client.driver)
    #     uber_page_email_enter.uber_page(username)

    def uber_page_email1(self, client):
        login_data = JsonReader.get_data(
            "uber_login.json",
            "login_data"
        )

        uber_page_email_enter = uberpage(client.driver)

        uber_page_email_enter.uber_page(
            login_data["email"]
        )

    def uber_page_password1(self, client):
        login_data = JsonReader.get_data(
            "uber_login.json",
            "login_data"
        )

        uber_page_password_enter = uberpage(client.driver)

        uber_page_password_enter.enter_password(
            login_data["password"]
        )






    def uber_submit(self,client):
        uber = uberpage(client.driver)
        uber.uber_page_submit()

    def click_on_more_options(self, client):

        Uber_more_options = uberpage(client.driver)
        Uber_more_options.click_more_options()


    def click_on_password_option(self, client):
        option = uberpage(client.driver)
        option.click_password_option()


    def click_on_password(self, client):
        click_password = uberpage(client.driver)
        click_password.enter_password(
            ConfigReader.get_uber_password()
        )

    # def click_on_password(self, client, password):
    #     click_password = uberpage(client.driver)
    #     click_password.enter_password(password)



    def click_next_button(self, client):

        click = uberpage(client.driver)
        click.click_next()

    def click_vehicles_beta(self,client):
        vehicles_beta = uberpage(client.driver)
        vehicles_beta.click_vehicles_beta()


    def click_on_filter(self,client):
        page = uberpage(client.driver)
        page.click_filter()

    def test_all_filters(self, client):
        page = uberpage(client.driver)

        for index in range(31):

            page.click_filter()
            page.click_checkboxes(index)
            page.click_apply()

    def click_on_add_vehicle(self, client):
        page = uberpage(client.driver)
        page.click_add_vehicle()

    # def add_vehicle_id(self, client):
    #     page = uberpage(client.driver)
    #     page.add_vehicle_name("Prod")

    def add_vehicle_id(self, client):
        page = uberpage(client.driver)

        vehicle_name = generate_vehicle_name()

        client.vehicle_name = vehicle_name

        page.add_vehicle_name(vehicle_name)

    # def add_vehicle_id(self, client):
    #     page = uberpage(client.driver)
    #
    #     vehicle_data = JsonReader.get_data(
    #         "vehicle_data.json",
    #         "invalid_vehicle"
    #     )
    #
    #     vehicle_name = vehicle_data["name"]
    #     client.vehicle_name = vehicle_name
    #
    #     page.add_vehicle_name(vehicle_name)

    def add_optional_id(self, client):
        page = uberpage(client.driver)
        page.add_optional_name("hey")

    def add_document_file_vehicle_registration(self, client):
        page = uberpage(client.driver)
        page.add_document_file(r"C:\Users\DELL\Downloads\uberss.PNG")

    def click_on_submit_button(self, client):
        page = uberpage(client.driver)
        page.click_submit_button()


    # def verify_vehicle_added(self,client):
    #     page = uberpage(client.driver)
    #     page.verify_vehicle_added()

    # def verify_vehicle_added(self, client):
    #     page = uberpage(client.driver)
    #     page.verify_vehicle_added(client.vehicle_name)

    def verify_driver_added(self, client):
        verification = UberVerification(client.driver)
        verification.verify_driver_added()

    def verify_vehicle_added(self, client):
        verification = UberVerification(client.driver)
        verification.verify_vehicle_added(client.vehicle_name)

    def click_on_tickets(self,client):
        page = uberpage(client.driver)
        page.click_tickets()

    def create_new_ticket(self, client):
        page = uberpage(client.driver)
        page.create_new_ticket()


    def choose_vehicle(self, client):
        page = uberpage(client.driver)
        page.choose_vehicle()

    def choose_issue_type(self, client):
        page = uberpage(client.driver)
        page.choose_issue_type()

    def click_submt_and_claim(self, client):
        page = uberpage(client.driver)
        page.click_on_submmit_and_claim()

    def enter_description(self, client):
        page = uberpage(client.driver)
        page.enter_description("uber@123")

    def click_drivers(self,client):
        page = uberpage(client.driver)
        page.click_driver()

    def click_add_drivers(self,client):
        page = uberpage(client.driver)
        page.click_add_driver()

    def add_phone_number(self, client):
        page = uberpage(client.driver)
        page.add_phone_number()


    def add_email_id(self, client):
        page = uberpage(client.driver)
        page.add_email_id()

    def add_first_name(self,client):
        page = uberpage(client.driver)
        page.add_first_name()

    def add_last_name(self,client):
        page = uberpage(client.driver)
        page.add_last_name()

    def submit_add_driver(self, client):

        page = uberpage(client.driver)
        page.submit_add_driver()


    def scroll_to_bottom(self, client):
        page = uberpage(client.driver)
        page.scroll_to_last()



    def scroll_into_vehicle_view(self, client):
        page = uberpage(client.driver)
        page.scroll_to_vehicle_view()


    def click_on_vehicles_tab(self, client):
        page = uberpage(client.driver)
        page.click_vehicles_tab()


    def click_on_add_vehicle_vo(self,client):
        page = uberpage(client.driver)
        page.click_add_vehicle_vo()


    def add_licence_plate_number(self,client):
        page = uberpage(client.driver)
        page.add_licence_plate_number()

    def click_on_vehicles(self, client):
        page = uberpage(client.driver)
        page.click_vehicles()


