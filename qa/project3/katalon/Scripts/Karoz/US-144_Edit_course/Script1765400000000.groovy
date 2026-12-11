import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()

// Emily owns the course SECJ3343
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'emily@student.utm.my'])

// Step 1: open Course Settings from the three dots
WebUI.waitForElementClickable(findTestObject('Course/card_NewCourse'), 30)
WebUI.click(findTestObject('Course/card_NewCourse'))
WebUI.delay(1)
WebUI.waitForElementClickable(findTestObject('Course/button_ThreeDots'), 30)
WebUI.click(findTestObject('Course/button_ThreeDots'))
WebUI.delay(1)
WebUI.waitForElementClickable(findTestObject('Course/menu_CourseSettings'), 30)
WebUI.click(findTestObject('Course/menu_CourseSettings'))
WebUI.delay(1)
WebUI.verifyElementPresent(findTestObject('Course/tab_General'), 30)
WebUI.verifyElementPresent(findTestObject('Course/tab_DangerZone'), 30)

// Step 2: change the title, description and colour, then save
WebUI.waitForElementVisible(findTestObject('Course/input_Title'), 30)
WebUI.setText(findTestObject('Course/input_Title'), 'SECJ3343 SQA')
WebUI.waitForElementVisible(findTestObject('Course/input_Description'), 30)
WebUI.setText(findTestObject('Course/input_Description'), 'Updated')
WebUI.waitForElementClickable(findTestObject('Course/button_Green'), 30)
WebUI.click(findTestObject('Course/button_Green'))
WebUI.delay(1)
WebUI.waitForElementClickable(findTestObject('Course/button_UpdateCourse'), 30)
WebUI.click(findTestObject('Course/button_UpdateCourse'))

// Check 1: the message must show
WebUI.verifyElementPresent(findTestObject('Course/toast_Updated'), 5, FailureHandling.CONTINUE_ON_FAILURE)

// Step 3, check 2: the list shows the new title and the green colour
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/courses')
WebUI.verifyElementPresent(findTestObject('Course/card_EditedCourse'), 30, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.verifyMatch(WebUI.getAttribute(findTestObject('Course/header_EditedCourseColor'), 'style'), '.*16, 185, 129.*', true, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
