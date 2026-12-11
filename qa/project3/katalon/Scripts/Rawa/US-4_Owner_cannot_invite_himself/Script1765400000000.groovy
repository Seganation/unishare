import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

WebUI.openBrowser('')
WebUI.maximizeWindow()

// David owns the course SECJ3343
WebUI.callTestCase(findTestCase('Common/Login'), [('email') : 'david@student.utm.my'])
WebUI.navigateToUrl(GlobalVariable.baseUrl + '/courses/cp3courserawa01/collaborators')
WebUI.verifyElementPresent(findTestObject('Collaborators/text_ManageAccess'), 30)

// Step 1: David types his own email and sends the invite
WebUI.waitForElementVisible(findTestObject('Collaborators/input_InviteEmail'), 30)
WebUI.setText(findTestObject('Collaborators/input_InviteEmail'), 'david@student.utm.my')
WebUI.waitForElementClickable(findTestObject('Collaborators/button_SendInvite'), 30)
WebUI.click(findTestObject('Collaborators/button_SendInvite'))

// Check 1: the error message must show
WebUI.verifyElementPresent(findTestObject('Collaborators/text_CannotInviteYourself'), 5, FailureHandling.CONTINUE_ON_FAILURE)

// Check 2: nobody was added
WebUI.verifyElementPresent(findTestObject('Collaborators/text_NoCollaborators'), 30, FailureHandling.CONTINUE_ON_FAILURE)
WebUI.delay(2)
WebUI.takeScreenshot()
WebUI.closeBrowser()
