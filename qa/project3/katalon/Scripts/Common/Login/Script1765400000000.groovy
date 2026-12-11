import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.navigateToUrl(GlobalVariable.baseUrl + '/login')
WebUI.waitForElementVisible(findTestObject('Login/input_Email'), 60)
WebUI.delay(3)
WebUI.setText(findTestObject('Login/input_Email'), email)
WebUI.setText(findTestObject('Login/input_Password'), GlobalVariable.password)
WebUI.waitForElementClickable(findTestObject('Login/button_SignIn'), 30)
WebUI.click(findTestObject('Login/button_SignIn'))
WebUI.delay(1)
WebUI.waitForElementVisible(findTestObject('Nav/link_Courses'), 60)
WebUI.delay(1)
