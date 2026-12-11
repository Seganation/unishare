import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'sarah@student.utm.my'])

// Step 1: open the Create New Course page
WebUI.waitForElementClickable(findTestObject('Course/button_CreateNewCourse'), 30)
WebUI.click(findTestObject('Course/button_CreateNewCourse'))
WebUI.delay(1)

// Step 2: type the title and description
WebUI.waitForElementVisible(findTestObject('Course/input_Title'), 30)
WebUI.setText(findTestObject('Course/input_Title'), 'SECJ3343 Software Quality Assurance')
WebUI.waitForElementVisible(findTestObject('Course/input_Description'), 30)
WebUI.setText(findTestObject('Course/input_Description'), 'Test design techniques and TestLink')

// Step 3, check 1: Purple is already selected
WebUI.verifyElementText(findTestObject('Course/text_SelectedColor'), 'Purple')

// Step 4: create the course
WebUI.waitForElementClickable(findTestObject('Course/button_CreateCourse'), 30)
WebUI.click(findTestObject('Course/button_CreateCourse'))

// Check 2: the message must show
WebUI.verifyElementPresent(findTestObject('Course/toast_Created'), 5, FailureHandling.CONTINUE_ON_FAILURE)

// Check 3: the course is in the list with a purple header (the list needs a refresh first)
WebUI.refresh()
WebUI.verifyElementPresent(findTestObject('Course/card_NewCourse'), 30, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.verifyMatch(WebUI.getAttribute(findTestObject('Course/header_NewCourseColor'), 'style'), '.*168, 85, 247.*', true, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
