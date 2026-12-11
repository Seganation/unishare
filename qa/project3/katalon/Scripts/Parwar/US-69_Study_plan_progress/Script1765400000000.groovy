import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'sarah@student.utm.my'])
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/courses/cp3courseparwar')
WebUI.waitForElementClickable(findTestObject('Plan/tab_StudyPlans'), 30)
WebUI.click(findTestObject('Plan/tab_StudyPlans'))
WebUI.delay(1)
WebUI.waitForElementClickable(findTestObject('Plan/button_ViewPlan'), 30)
WebUI.click(findTestObject('Plan/button_ViewPlan'))
WebUI.delay(1)

// Step 1: a new plan is at 0%
WebUI.verifyElementPresent(findTestObject('Plan/text_OverallProgress'), 30)
WebUI.verifyElementText(findTestObject('Plan/text_OverallProgress'), '0%')
WebUI.waitForElementClickable(findTestObject('Plan/button_Week1'), 30)
WebUI.click(findTestObject('Plan/button_Week1'))
WebUI.delay(1)

// Step 2: tick 1 task out of 8
WebUI.waitForElementClickable(findTestObject('Plan/checkbox_Week1Task1'), 30)
WebUI.click(findTestObject('Plan/checkbox_Week1Task1'))
WebUI.verifyElementPresent(findTestObject('Plan/toast_TaskUpdated'), 5, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.verifyElementText(findTestObject('Plan/text_OverallProgress'), '13%', FailureHandling.CONTINUE_ON_FAILURE)
WebUI.verifyElementText(findTestObject('Plan/text_WeekProgress'), '25%', FailureHandling.CONTINUE_ON_FAILURE)

// Step 3: tick the other 3 tasks of week 1
WebUI.waitForElementClickable(findTestObject('Plan/checkbox_Week1Task2'), 30)
WebUI.click(findTestObject('Plan/checkbox_Week1Task2'))
WebUI.delay(1)
WebUI.delay(5)
WebUI.waitForElementClickable(findTestObject('Plan/checkbox_Week1Task3'), 30)
WebUI.click(findTestObject('Plan/checkbox_Week1Task3'))
WebUI.delay(1)
WebUI.delay(5)
WebUI.waitForElementClickable(findTestObject('Plan/checkbox_Week1Task4'), 30)
WebUI.click(findTestObject('Plan/checkbox_Week1Task4'))
WebUI.delay(1)
WebUI.delay(6)
WebUI.verifyElementText(findTestObject('Plan/text_OverallProgress'), '50%', FailureHandling.CONTINUE_ON_FAILURE)
WebUI.verifyElementText(findTestObject('Plan/text_WeekProgress'), '100%', FailureHandling.CONTINUE_ON_FAILURE)

// Step 4: untick one task
WebUI.waitForElementClickable(findTestObject('Plan/checkbox_Week1Task4'), 30)
WebUI.click(findTestObject('Plan/checkbox_Week1Task4'))
WebUI.delay(1)
WebUI.delay(6)
WebUI.verifyElementText(findTestObject('Plan/text_OverallProgress'), '38%', FailureHandling.CONTINUE_ON_FAILURE)
WebUI.verifyElementText(findTestObject('Plan/text_WeekProgress'), '75%', FailureHandling.CONTINUE_ON_FAILURE)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
