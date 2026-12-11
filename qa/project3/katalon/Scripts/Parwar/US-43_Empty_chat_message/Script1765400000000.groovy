import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'sarah@student.utm.my'])
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/ai')
WebUI.waitForElementVisible(findTestObject('Chat/input_Message'), 60)
WebUI.delay(3)

// Step 1: empty box, Send must be off
WebUI.verifyElementNotClickable(findTestObject('Chat/button_Send'))

// Step 2: type 5 spaces and press Enter
WebUI.sendKeys(findTestObject('Chat/input_Message'), '     ')
WebUI.sendKeys(findTestObject('Chat/input_Message'), org.openqa.selenium.Keys.chord(org.openqa.selenium.Keys.ENTER))

// Check: no message may appear in the chat
WebUI.delay(3)
WebUI.verifyElementNotPresent(findTestObject('Chat/message_User'), 3, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
