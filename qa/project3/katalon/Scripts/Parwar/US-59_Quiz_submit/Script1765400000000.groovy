import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'sarah@student.utm.my'])
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/courses/cp3courseparwar')
WebUI.waitForElementClickable(findTestObject('Quiz/tab_Quizzes'), 30)
WebUI.click(findTestObject('Quiz/tab_Quizzes'))
WebUI.delay(1)
WebUI.waitForElementClickable(findTestObject('Quiz/button_TakeQuiz'), 30)
WebUI.click(findTestObject('Quiz/button_TakeQuiz'))
WebUI.delay(1)

// Step 1: nothing answered yet
WebUI.verifyElementPresent(findTestObject('Quiz/text_Answered'), 30)
WebUI.verifyElementText(findTestObject('Quiz/text_Answered'), '0 of 5 answered')
WebUI.verifyElementText(findTestObject('Quiz/text_Complete'), '0% complete')
WebUI.verifyElementNotClickable(findTestObject('Quiz/button_Previous'))

// Step 2: answer questions 1 to 4
for (int i = 1; i <= 4; i++) {
WebUI.waitForElementClickable(findTestObject('Quiz/option_True'), 30)
WebUI.click(findTestObject('Quiz/option_True'))
WebUI.delay(1)
WebUI.waitForElementClickable(findTestObject('Quiz/button_Next'), 30)
WebUI.click(findTestObject('Quiz/button_Next'))
WebUI.delay(1)
}
WebUI.verifyElementText(findTestObject('Quiz/text_Answered'), '4 of 5 answered')
WebUI.verifyElementText(findTestObject('Quiz/text_Complete'), '80% complete')

// Step 3: question 5 has no answer so Submit must be off
WebUI.verifyElementNotClickable(findTestObject('Quiz/button_SubmitQuiz'))
WebUI.verifyElementPresent(findTestObject('Quiz/text_PleaseAnswerAll'), 30)
WebUI.takeScreenshot()

// Step 4: answer question 5 and Submit must be on
WebUI.waitForElementClickable(findTestObject('Quiz/option_True'), 30)
WebUI.click(findTestObject('Quiz/option_True'))
WebUI.delay(1)
WebUI.verifyElementText(findTestObject('Quiz/text_Answered'), '5 of 5 answered')
WebUI.verifyElementText(findTestObject('Quiz/text_Complete'), '100% complete')
WebUI.verifyElementClickable(findTestObject('Quiz/button_SubmitQuiz'))

// Step 5: submit, the quiz closes and the results show
WebUI.waitForElementClickable(findTestObject('Quiz/button_SubmitQuiz'), 30)
WebUI.click(findTestObject('Quiz/button_SubmitQuiz'))
WebUI.verifyElementNotPresent(findTestObject('Quiz/button_SubmitQuiz'), 20)
WebUI.delay(3)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
