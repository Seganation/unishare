import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()

// Step 1: sign in as Sarah
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/login')
WebUI.delay(3)
WebUI.waitForElementVisible(findTestObject('Login/input_Email'), 30)
WebUI.setText(findTestObject('Login/input_Email'), 'sarah@student.utm.my')
WebUI.waitForElementVisible(findTestObject('Login/input_Password'), 30)
WebUI.setText(findTestObject('Login/input_Password'), 'admin123')
WebUI.waitForElementClickable(findTestObject('Login/button_SignIn'), 30)
WebUI.click(findTestObject('Login/button_SignIn'))

// Check 1: the Welcome Back screen shows
WebUI.verifyElementPresent(findTestObject('Login/text_WelcomeBackOverlay'), 30)

// Step 2, check 2: we end on the Courses page
WebUI.verifyElementPresent(findTestObject('Nav/link_Courses'), 30)
WebUI.verifyMatch(WebUI.getUrl(), '.*/courses', true)
WebUI.takeScreenshot()

// Check 3: the session belongs to Sarah and she is APPROVED
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/api/auth/session')
WebUI.verifyTextPresent('Sarah Ahmed', false)
WebUI.verifyTextPresent('APPROVED', false)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
