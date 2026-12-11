import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()

// John is only a contributor in Data Structures, Sarah owns it
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'john@student.utm.my'])
WebUI.waitForElementClickable(findTestObject('Course/card_DSA'), 30)
WebUI.click(findTestObject('Course/card_DSA'))
WebUI.delay(1)
WebUI.waitForElementVisible(findTestObject('Quiz/tab_Quizzes'), 60)

// Step 1: John tries to open the settings page by its link
WebUI.navigateToUrl(WebUI.getUrl() + '/settings')

// Check: John is blocked and cannot see the settings form
WebUI.verifyElementPresent(findTestObject('Course/text_AccessDenied'), 30)
WebUI.verifyElementPresent(findTestObject('Course/text_OnlyOwner'), 30)
WebUI.verifyElementNotPresent(findTestObject('Course/button_UpdateCourse'), 3)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
