import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'sarah@student.utm.my'])

// Step 1: open My Articles and start a new article
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/my-articles')
WebUI.waitForElementClickable(findTestObject('Articles/button_CreateNewArticle'), 30)
WebUI.click(findTestObject('Articles/button_CreateNewArticle'))
WebUI.delay(1)

// Step 2: fill the form and save it as draft
WebUI.waitForElementVisible(findTestObject('Articles/input_Title'), 30)
WebUI.setText(findTestObject('Articles/input_Title'), 'Intro to Boundary Value Analysis')
WebUI.waitForElementVisible(findTestObject('Articles/input_Excerpt'), 30)
WebUI.setText(findTestObject('Articles/input_Excerpt'), 'Short guide to BVA')
WebUI.waitForElementVisible(findTestObject('Articles/input_Tags'), 30)
WebUI.setText(findTestObject('Articles/input_Tags'), 'Testing, QA')
WebUI.waitForElementClickable(findTestObject('Articles/editor_Content'), 30)
WebUI.click(findTestObject('Articles/editor_Content'))
WebUI.delay(1)
WebUI.sendKeys(findTestObject('Articles/editor_Content'), 'BVA tests the values at the edges of a range.')
WebUI.waitForElementClickable(findTestObject('Articles/button_SaveDraft'), 30)
WebUI.click(findTestObject('Articles/button_SaveDraft'))

// Check 1: the message must show
WebUI.verifyElementPresent(findTestObject('Articles/toast_SavedAsDraft'), 5, FailureHandling.CONTINUE_ON_FAILURE)

// Step 3, check 2: the article must be in the list as DRAFT
WebUI.delay(3)
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/my-articles')
WebUI.verifyElementPresent(findTestObject('Articles/card_Article'), 30, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.verifyElementPresent(findTestObject('Articles/badge_Draft'), 30, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
