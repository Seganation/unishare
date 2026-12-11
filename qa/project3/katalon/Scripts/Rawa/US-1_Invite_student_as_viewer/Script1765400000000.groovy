import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()

// David owns the course SECJ3343
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'david@student.utm.my'])

// Step 1: open the Collaborators page
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/courses/cp3courserawa01/collaborators')
WebUI.verifyElementPresent(findTestObject('Collaborators/text_ManageAccess'), 30)

// Step 2 and 3: type the email, choose Viewer and send the invite
WebUI.waitForElementVisible(findTestObject('Collaborators/input_InviteEmail'), 30)
WebUI.setText(findTestObject('Collaborators/input_InviteEmail'), 'lisa@student.utm.my')
WebUI.waitForElementClickable(findTestObject('Collaborators/select_Role'), 30)
WebUI.click(findTestObject('Collaborators/select_Role'))
WebUI.delay(1)
WebUI.waitForElementClickable(findTestObject('Collaborators/option_Viewer'), 30)
WebUI.click(findTestObject('Collaborators/option_Viewer'))
WebUI.delay(1)
WebUI.waitForElementClickable(findTestObject('Collaborators/button_SendInvite'), 30)
WebUI.click(findTestObject('Collaborators/button_SendInvite'))
WebUI.delay(1)

// Check: Lisa must be in the list now
WebUI.verifyElementPresent(findTestObject('Collaborators/row_Lisa'), 5, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
