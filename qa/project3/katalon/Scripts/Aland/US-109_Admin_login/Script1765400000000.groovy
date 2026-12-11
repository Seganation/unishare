import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()

// Step 1: sign in as admin
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/login')
WebUI.delay(3)
WebUI.waitForElementVisible(findTestObject('Login/input_Email'), 30)
WebUI.setText(findTestObject('Login/input_Email'), 'admin@unishare.com')
WebUI.waitForElementVisible(findTestObject('Login/input_Password'), 30)
WebUI.setText(findTestObject('Login/input_Password'), 'admin123')
WebUI.waitForElementClickable(findTestObject('Login/button_SignIn'), 30)
WebUI.click(findTestObject('Login/button_SignIn'))
WebUI.verifyElementPresent(findTestObject('Login/text_WelcomeBackOverlay'), 30)

// Check 1: admin goes to the approvals page
WebUI.verifyElementPresent(findTestObject('Admin/text_StudentApprovals'), 90)
WebUI.verifyElementPresent(findTestObject('Admin/text_UNIShareAdmin'), 30)
WebUI.verifyMatch(WebUI.getUrl(), '.*/admin/approvals', true)

// Step 2, check 2: /admin and /courses both send the admin back there
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/admin')
WebUI.verifyElementPresent(findTestObject('Admin/text_StudentApprovals'), 90)
WebUI.verifyMatch(WebUI.getUrl(), '.*/admin/approvals', true)
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/courses')
WebUI.verifyElementPresent(findTestObject('Admin/text_StudentApprovals'), 90)
WebUI.verifyMatch(WebUI.getUrl(), '.*/admin/approvals', true)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
