
from pages.base_page import BasePage
from locators.uber.uber_locators import UberSupplierLocator


class UberVerification(BasePage):

    def verify_vehicle_added(self, expected):

        actual = self.get_text(UberSupplierLocator.VEHICLE_ADDED)

        assert actual == expected, (
            f"Vehicle verification failed. "
            f"Expected: {expected}, Actual: {actual}"
        )

        print(f"Vehicle added successfully: {actual}")

    def verify_toaster_message(self, expected):
        actual = self.get_text(UberSupplierLocator.TOASTER)

        assert expected in actual, (
            f"Toaster verification failed. "
            f"Expected: {expected}, Actual: {actual}"
        )

        print(f"Toaster verified successfully: {actual}")

    def verify_driver_added(self):
        actual = self.get_text(UberSupplierLocator.TOASTER)

        assert actual.strip(), "Driver success toaster message is empty"

        print(f"Driver verification successful: {actual}")