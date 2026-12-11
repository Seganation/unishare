import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/login')
WebUI.delay(3)

// Step 1: email that does not exist
WebUI.waitForElementVisible(findTestObject('Login/input_Email'), 30)
WebUI.setText(findTestObject('Login/input_Email'), 'missing.qa@example.com')
WebUI.waitForElementVisible(findTestObject('Login/input_Password'), 30)
WebUI.setText(findTestObject('Login/input_Password'), 'admin123')
WebUI.waitForElementClickable(findTestObject('Login/button_SignIn'), 30)
WebUI.click(findTestObject('Login/button_SignIn'))
WebUI.verifyElementPresent(findTestObject('Login/text_ErrorMessage'), 30)
WebUI.verifyMatch(WebUI.getUrl(), '.*/login', true)
WebUI.takeScreenshot()

// Step 2: real email with a wrong password, the error must be the same
WebUI.refresh()
WebUI.delay(3)
WebUI.waitForElementVisible(findTestObject('Login/input_Email'), 30)
WebUI.setText(findTestObject('Login/input_Email'), 'sarah@student.utm.my')
WebUI.waitForElementVisible(findTestObject('Login/input_Password'), 30)
WebUI.setText(findTestObject('Login/input_Password'), 'Wrong123!')
WebUI.waitForElementClickable(findTestObject('Login/button_SignIn'), 30)
WebUI.click(findTestObject('Login/button_SignIn'))
WebUI.verifyElementPresent(findTestObject('Login/text_ErrorMessage'), 30)
WebUI.verifyMatch(WebUI.getUrl(), '.*/login', true)
WebUI.takeScreenshot()

// Step 3: correct password works and the error is gone
WebUI.waitForElementVisible(findTestObject('Login/input_Password'), 30)
WebUI.setText(findTestObject('Login/input_Password'), 'admin123')
WebUI.waitForElementClickable(findTestObject('Login/button_SignIn'), 30)
WebUI.click(findTestObject('Login/button_SignIn'))
WebUI.verifyElementPresent(findTestObject('Nav/link_Courses'), 30)
WebUI.verifyMatch(WebUI.getUrl(), '.*/courses', true)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
