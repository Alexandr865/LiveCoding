import random
import allure
import pytest
from base.base_test import BaseTest
import time

@allure.feature("Profile Functionality")
class TestProfileFeature(BaseTest):

    @allure.title("Change Profile name")
    @allure.severity("Critical")
    @pytest.mark.smoke
    def test_change_profile_name(self):
        self.login_page.open()
        self.login_page.enter_login(self.data.LOGIN)
        self.login_page.enter_password(self.data.PASSWORD)
        self.login_page.click_submit_button()
        self.dashboard_page.is_opened()
        #time.sleep(3)
        self.dashboard_page.click_my_info_link()
        #time.sleep(10)
        self.personal_page.is_opened()
        #time.sleep(3)
        self.personal_page.change_name(f"Test {random.randint(1, 100)}")
        #time.sleep(3)
        self.personal_page.save_changes()
        #time.sleep(3)
        self.personal_page.is_changes_saved()
        #time.sleep(3)
        self.personal_page.make_screenshot("Success")
