
from appium import webdriver
from appium.options.android import UiAutomator2Options
import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Step 1: Configure Android device
options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.device_name = "Pixel_7"
options.udid = "emulator-5554"
options.app_package = "com.android.settings"
options.app_activity = "com.android.settings.Settings"
options.no_reset = True

driver = None

try:
    # Step 2: Connect to Appium
    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    print("Appium connection successful!")

    # Step 3: Open Android Settings
    driver.activate_app("com.android.settings")
    time.sleep(3)

    # Step 4: Identify current screen
    print("Current package:", driver.current_package)
    print("Current activity:", driver.current_activity)

    # Step 5: Capture current screen hierarchy
    print("\nCurrent page source:")
    print(driver.page_source)

    search_bar = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, "com.android.settings:id/search_action_bar")
        )
    )

    search_bar.click()

    print("Settings search bar clicked successfully!")

except Exception as e:
    print("Automation error:", e)

finally:
    # Step 6: Close Appium session
    if driver:
        driver.quit()
        print("\nAppium session closed successfully!")
