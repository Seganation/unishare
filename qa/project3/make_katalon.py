"""Writes the Katalon Studio project qa/project3/katalon (object repository, test cases, suites, profile).
Usage: python3 -I qa/project3/make_katalon.py"""
import os
import re
import uuid
from xml.sax.saxutils import escape

K = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'katalon')
X = '<?xml version="1.0" encoding="UTF-8"?>\n'


def gid(s):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, 'unishare-p3/' + s))


def w(p, text):
    p = os.path.join(K, p)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        f.write(text)


def has(tag, s):
    return f"//{tag}[contains(normalize-space(.),\"{s}\")]"


def card(title):
    return f"//a[starts-with(@href,'/courses/')][.//h3[normalize-space(.)='{title}']]"


w('UniShare_Project3.prj', X + f'''<Project>
   <description></description>
   <name>UniShare_Project3</name>
   <tag></tag>
   <UUID>{gid("prj")}</UUID>
   <pageLoadTimeout>60</pageLoadTimeout>
   <type>WEBUI</type>
</Project>
''')
w('Profiles/default.glbl', X + '''<GlobalVariableEntities>
   <description></description>
   <name>default</name>
   <tag></tag>
   <defaultProfile>true</defaultProfile>
''' + ''.join(f'''   <GlobalVariableEntity>
      <description></description>
      <initValue>{v}</initValue>
      <name>{n}</name>
   </GlobalVariableEntity>
''' for n, v in [('baseUrl', "'http://localhost:3000'"), ('password', "'admin123'")]) + '</GlobalVariableEntities>\n')

SQA, SQA2 = 'SECJ3343 Software Quality Assurance', 'SECJ3343 SQA'
COLOR = "//div[contains(@style,'background-color')]"
ART = "//*[@data-slot='card'][contains(.,'Intro to Boundary Value Analysis')]"
OBJ = {
    'Login/input_Email': "//input[@id='email']",
    'Login/input_Password': "//input[@id='password']",
    'Login/button_SignIn': "//button[@type='submit']",
    'Login/text_WelcomeBackOverlay': "//h3[normalize-space(.)='Welcome Back!']",
    'Login/text_ErrorMessage': "//p[normalize-space(.)='Invalid email or password']",
    'Nav/link_Courses': "//nav//a[@href='/courses'][contains(.,'Courses')]",
    'Admin/text_StudentApprovals': "//*[normalize-space(text())='Student Approvals']",
    'Admin/text_UNIShareAdmin': "//*[contains(normalize-space(text()),'UNIShare Admin')]",
    'Collaborators/text_ManageAccess': has('p', 'Manage who has access to ' + SQA),
    'Collaborators/input_InviteEmail': "//input[@placeholder='colleague@university.edu']",
    'Collaborators/select_Role': "//button[@role='combobox']",
    'Collaborators/option_Viewer': "//*[@role='option'][contains(.,'Viewer')]",
    'Collaborators/button_SendInvite': has('button', 'Send Invite'),
    'Collaborators/row_Lisa': "//p[normalize-space(.)='lisa@student.utm.my']",
    'Collaborators/text_CannotInviteYourself': has('*', "can't invite yourself"),
    'Collaborators/text_NoCollaborators': has('p', 'No collaborators yet'),
    'Articles/button_CreateNewArticle': "//a[@href='/my-articles/new']//button",
    'Articles/input_Title': "//input[@id='title']",
    'Articles/input_Excerpt': "//textarea[@id='excerpt']",
    'Articles/input_Tags': "//input[@id='tags']",
    'Articles/editor_Content': "//div[contains(@class,'bn-editor')]",
    'Articles/button_SaveDraft': has('button', 'Save Draft'),
    'Articles/toast_SavedAsDraft': "//*[normalize-space(text())='Article saved as draft']",
    'Articles/card_Article': ART,
    'Articles/badge_Draft': ART + "//*[normalize-space(text())='DRAFT']",
    'Course/button_CreateNewCourse': "//a[@href='/courses/new']",
    'Course/input_Title': "//input[@id='title']",
    'Course/input_Description': "//textarea[@id='description']",
    'Course/text_SelectedColor': "//span[contains(normalize-space(.),'Selected Color:')]/span",
    'Course/button_Green': "//button[@aria-label='Select Green color']",
    'Course/button_CreateCourse': "//button[@type='submit'][contains(.,'Create Course')]",
    'Course/button_UpdateCourse': "//button[@type='submit'][contains(.,'Update Course')]",
    'Course/toast_Created': "//*[normalize-space(text())='Course created successfully!']",
    'Course/toast_Updated': "//*[normalize-space(text())='Course updated successfully!']",
    'Course/card_NewCourse': card(SQA),
    'Course/card_EditedCourse': card(SQA2),
    'Course/header_NewCourseColor': card(SQA) + COLOR,
    'Course/header_EditedCourseColor': card(SQA2) + COLOR,
    'Course/card_DSA': card('Data Structures & Algorithms'),
    'Course/button_ThreeDots': "//button[@aria-haspopup='menu'][.//*[contains(@class,'lucide-ellipsis-vertical') or contains(@class,'lucide-more-vertical')]][not(ancestor::nav)]",
    'Course/menu_CourseSettings': "//*[@role='menuitem'][contains(.,'Course Settings')]",
    'Course/tab_General': has('button', 'General'),
    'Course/tab_DangerZone': has('button', 'Danger Zone'),
    'Course/text_AccessDenied': "//h1[normalize-space(.)='Access Denied']",
    'Course/text_OnlyOwner': "//p[normalize-space(.)='Only the course owner can access settings.']",
    'Quiz/tab_Quizzes': "//*[@role='tab'][contains(.,'Quizzes')]",
    'Quiz/button_TakeQuiz': "//button[normalize-space(.)='Take Quiz']",
    'Quiz/text_Answered': "//p[contains(normalize-space(.),'of 5 answered')]",
    'Quiz/text_Complete': "//p[contains(normalize-space(.),'% complete')]",
    'Quiz/button_Previous': "//button[normalize-space(.)='Previous']",
    'Quiz/button_Next': "//button[normalize-space(.)='Next']",
    'Quiz/option_True': "//label[normalize-space(.)='True']",
    'Quiz/button_SubmitQuiz': "//button[normalize-space(.)='Submit Quiz']",
    'Quiz/text_PleaseAnswerAll': "//p[normalize-space(.)='Please answer all questions before submitting']",
    'Plan/tab_StudyPlans': "//*[@role='tab'][contains(.,'Study Plans')]",
    'Plan/button_ViewPlan': has('button', 'View Plan'),
    'Plan/text_OverallProgress': "//span[contains(normalize-space(.),'tasks completed')]/following-sibling::span",
    'Plan/button_Week1': has('button', 'Week 1: Test design'),
    'Plan/text_WeekProgress': "//span[normalize-space(.)='Week Progress']/following-sibling::span",
    'Plan/toast_TaskUpdated': "//*[normalize-space(text())='Task updated']",
    'Chat/input_Message': "//textarea[@placeholder='Ask AI anything...']",
    'Chat/button_Send': "//form[.//textarea[@placeholder='Ask AI anything...']]//button[@type='submit']",
    'Chat/message_User': "//div[contains(@class,'is-user') and contains(@class,'group')]",
}
for i in range(1, 5):
    OBJ[f'Plan/checkbox_Week1Task{i}'] = f"//p[normalize-space(.)='Week 1 task {i}']/ancestor::div[2]//button[@role='checkbox']"
for p, x in OBJ.items():
    w(f'Object Repository/{p}.rs', X + f'''<WebElementEntity>
   <description></description>
   <name>{p.split('/')[-1]}</name>
   <tag></tag>
   <elementGuidId>{gid("o/" + p)}</elementGuidId>
   <selectorCollection>
      <entry>
         <key>XPATH</key>
         <value>{escape(x)}</value>
      </entry>
      <entry>
         <key>BASIC</key>
         <value></value>
      </entry>
   </selectorCollection>
   <selectorMethod>XPATH</selectorMethod>
   <useRalativeImagePath>true</useRalativeImagePath>
</WebElementEntity>
''')

IMP = '''import static com.kms.katalon.core.testcase.TestCaseFactory.findTestCase
import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject

import com.kms.katalon.core.model.FailureHandling as FailureHandling
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable as GlobalVariable

'''


def q(v):
    return "'" + v.replace("'", "\\'") + "'"


def groovy(s):
    """Short lines -> Katalon code. A leading ~ means: log the failure but keep running the next steps."""
    out = []
    for l in s.strip().splitlines():
        l = l.strip()
        if not l:
            continue
        soft = l.startswith('~')
        l = l[1:] if soft else l
        fh = ', FailureHandling.CONTINUE_ON_FAILURE' if soft else ''
        c, _, r = l.partition(' ')
        a, _, v = r.partition(' ')
        ob = f"findTestObject('{a}')"
        out += {
            '#': lambda: ['\n// ' + r],
            'start': lambda: ["WebUI.openBrowser('')", 'WebUI.maximizeWindow()'],
            'login': lambda: [f"WebUI.callTestCase(findTestCase('Common/Login'), [('email') : {q(r)}])"],
            'end': lambda: ['WebUI.delay(2)', 'WebUI.takeScreenshot()', 'WebUI.closeBrowser()'],
            'shot': lambda: ['WebUI.takeScreenshot()'],
            'open': lambda: [f'WebUI.navigateToUrl(GlobalVariable.baseUrl + {q(r)})'],
            'wait': lambda: [f'WebUI.delay({r})'],
            'press': lambda: [f'WebUI.waitForElementClickable({ob}, 30)', f'WebUI.click({ob})'],
            'click': lambda: [f'WebUI.waitForElementClickable({ob}, 30)', f'WebUI.click({ob})', 'WebUI.delay(1)'],
            'type': lambda: [f'WebUI.waitForElementVisible({ob}, 30)', f'WebUI.setText({ob}, {q(v)})'],
            'see': lambda: [f'WebUI.verifyElementPresent({ob}, 30{fh})'],
            'msg': lambda: [f'WebUI.verifyElementPresent({ob}, 5{fh})'],
            'nosee': lambda: [f'WebUI.verifyElementNotPresent({ob}, 3{fh})'],
            'disabled': lambda: [f'WebUI.verifyElementNotClickable({ob}{fh})'],
            'enabled': lambda: [f'WebUI.verifyElementClickable({ob}{fh})'],
            'text': lambda: [f'WebUI.verifyElementText({ob}, {q(v)}{fh})'],
            'url': lambda: [f"WebUI.verifyMatch(WebUI.getUrl(), '.*{r}', true{fh})"],
            'color': lambda: [f"WebUI.verifyMatch(WebUI.getAttribute({ob}, 'style'), '.*{v}.*', true{fh})"],
        }.get(c, lambda: [l])()
    return IMP + '\n'.join(out) + '\n'


def tc(path, desc, code, variables=''):
    w(f'Test Cases/{path}.tc', X + f'''<TestCaseEntity>
   <description>{escape(desc)}</description>
   <name>{path.split('/')[-1]}</name>
   <tag></tag>
   <comment></comment>
   <recordOption>OTHER</recordOption>
   <testCaseGuid>{gid("t/" + path)}</testCaseGuid>
{variables}</TestCaseEntity>
''')
    w(f'Scripts/{path}/Script1765400000000.groovy', groovy(code))


tc('Common/Login', 'Opens the login page and signs in. Used by the other test cases.', '''
open /login
WebUI.waitForElementVisible(findTestObject('Login/input_Email'), 60)
wait 3
WebUI.setText(findTestObject('Login/input_Email'), email)
WebUI.setText(findTestObject('Login/input_Password'), GlobalVariable.password)
click Login/button_SignIn
WebUI.waitForElementVisible(findTestObject('Nav/link_Courses'), 60)
wait 1''', f'''   <variable>
      <defaultValue>'sarah@student.utm.my'</defaultValue>
      <description></description>
      <id>{gid("v/email")}</id>
      <masked>false</masked>
      <name>email</name>
   </variable>
''')

# tester -> [(test case name, description, steps)]
C = {
    'Rawa': [
        ('US-1_Invite_student_as_viewer', 'US-1 | Rawa | positive | Expected: Lisa is added with role Viewer and status Pending | Project 2: FAIL', f'''
start
# David owns the course SECJ3343
login david@student.utm.my
# Step 1: open the Collaborators page
open /courses/cp3courserawa01/collaborators
see Collaborators/text_ManageAccess
# Step 2 and 3: type the email, choose Viewer and send the invite
type Collaborators/input_InviteEmail lisa@student.utm.my
click Collaborators/select_Role
click Collaborators/option_Viewer
click Collaborators/button_SendInvite
# Check: Lisa must be in the list now
~msg Collaborators/row_Lisa
end'''),
        ('US-16_Create_article_draft', 'US-16 | Rawa | positive | Expected: message Article saved as draft and article listed as DRAFT | Project 2: FAIL', '''
start
login sarah@student.utm.my
# Step 1: open My Articles and start a new article
open /my-articles
click Articles/button_CreateNewArticle
# Step 2: fill the form and save it as draft
type Articles/input_Title Intro to Boundary Value Analysis
type Articles/input_Excerpt Short guide to BVA
type Articles/input_Tags Testing, QA
click Articles/editor_Content
WebUI.sendKeys(findTestObject('Articles/editor_Content'), 'BVA tests the values at the edges of a range.')
press Articles/button_SaveDraft
# Check 1: the message must show
~msg Articles/toast_SavedAsDraft
# Step 3, check 2: the article must be in the list as DRAFT
wait 3
open /my-articles
~see Articles/card_Article
~see Articles/badge_Draft
end'''),
        ('US-4_Owner_cannot_invite_himself', "US-4 | Rawa | negative | Expected: error You can't invite yourself and nobody added | Project 2: FAIL", '''
start
# David owns the course SECJ3343
login david@student.utm.my
open /courses/cp3courserawa01/collaborators
see Collaborators/text_ManageAccess
# Step 1: David types his own email and sends the invite
type Collaborators/input_InviteEmail david@student.utm.my
press Collaborators/button_SendInvite
# Check 1: the error message must show
~msg Collaborators/text_CannotInviteYourself
# Check 2: nobody was added
~see Collaborators/text_NoCollaborators
end'''),
    ],
    'Aland': [
        ('US-107_Student_login', 'US-107 | Aland | positive | Expected: Welcome Back, then /courses, session is Sarah APPROVED | Project 2: PASS', '''
start
# Step 1: sign in as Sarah
open /login
wait 3
type Login/input_Email sarah@student.utm.my
type Login/input_Password admin123
press Login/button_SignIn
# Check 1: the Welcome Back screen shows
see Login/text_WelcomeBackOverlay
# Step 2, check 2: we end on the Courses page
see Nav/link_Courses
url /courses
shot
# Check 3: the session belongs to Sarah and she is APPROVED
open /api/auth/session
WebUI.verifyTextPresent('Sarah Ahmed', false)
WebUI.verifyTextPresent('APPROVED', false)
end'''),
        ('US-109_Admin_login', 'US-109 | Aland | positive | Expected: admin ends on /admin/approvals | Project 2: PASS', '''
start
# Step 1: sign in as admin
open /login
wait 3
type Login/input_Email admin@unishare.com
type Login/input_Password admin123
press Login/button_SignIn
see Login/text_WelcomeBackOverlay
# Check 1: admin goes to the approvals page
WebUI.verifyElementPresent(findTestObject('Admin/text_StudentApprovals'), 90)
see Admin/text_UNIShareAdmin
url /admin/approvals
# Step 2, check 2: /admin and /courses both send the admin back there
open /admin
WebUI.verifyElementPresent(findTestObject('Admin/text_StudentApprovals'), 90)
url /admin/approvals
open /courses
WebUI.verifyElementPresent(findTestObject('Admin/text_StudentApprovals'), 90)
url /admin/approvals
end'''),
        ('US-110_Wrong_login', 'US-110 | Aland | negative | Expected: same error Invalid email or password both times and stays on /login | Project 2: PASS', '''
start
open /login
wait 3
# Step 1: email that does not exist
type Login/input_Email missing.qa@example.com
type Login/input_Password admin123
press Login/button_SignIn
see Login/text_ErrorMessage
url /login
shot
# Step 2: real email with a wrong password, the error must be the same
WebUI.refresh()
wait 3
type Login/input_Email sarah@student.utm.my
type Login/input_Password Wrong123!
press Login/button_SignIn
see Login/text_ErrorMessage
url /login
shot
# Step 3: correct password works and the error is gone
type Login/input_Password admin123
press Login/button_SignIn
see Nav/link_Courses
url /courses
end'''),
    ],
    'Karoz': [
        ('US-132_Create_course', 'US-132 | Karoz | positive | Expected: message Course created successfully! and purple course in the list | Project 2: FAIL', f'''
start
login sarah@student.utm.my
# Step 1: open the Create New Course page
click Course/button_CreateNewCourse
# Step 2: type the title and description
type Course/input_Title {SQA}
type Course/input_Description Test design techniques and TestLink
# Step 3, check 1: Purple is already selected
text Course/text_SelectedColor Purple
# Step 4: create the course
press Course/button_CreateCourse
# Check 2: the message must show
~msg Course/toast_Created
# Check 3: the course is in the list with a purple header (the list needs a refresh first)
WebUI.refresh()
~see Course/card_NewCourse
~color Course/header_NewCourseColor 168, 85, 247
end'''),
        ('US-144_Edit_course', 'US-144 | Karoz | positive | Expected: message Course updated successfully! and new title and green colour | Project 2: FAIL', f'''
start
# Emily owns the course SECJ3343
login emily@student.utm.my
# Step 1: open Course Settings from the three dots
click Course/card_NewCourse
click Course/button_ThreeDots
click Course/menu_CourseSettings
see Course/tab_General
see Course/tab_DangerZone
# Step 2: change the title, description and colour, then save
type Course/input_Title {SQA2}
type Course/input_Description Updated
click Course/button_Green
press Course/button_UpdateCourse
# Check 1: the message must show
~msg Course/toast_Updated
# Step 3, check 2: the list shows the new title and the green colour
open /courses
~see Course/card_EditedCourse
~color Course/header_EditedCourseColor 16, 185, 129
end'''),
        ('US-145_Non_owner_settings', 'US-145 | Karoz | negative | Expected: Access Denied, Only the course owner can access settings | Project 2: PASS', '''
start
# John is only a contributor in Data Structures, Sarah owns it
login john@student.utm.my
click Course/card_DSA
WebUI.waitForElementVisible(findTestObject('Quiz/tab_Quizzes'), 60)
# Step 1: John tries to open the settings page by its link
WebUI.navigateToUrl(WebUI.getUrl() + '/settings')
# Check: John is blocked and cannot see the settings form
see Course/text_AccessDenied
see Course/text_OnlyOwner
nosee Course/button_UpdateCourse
end'''),
    ],
    'Parwar': [
        ('US-59_Quiz_submit', 'US-59 | Parwar | positive | Expected: Submit Quiz works only after all 5 answers | Project 2: PASS', '''
start
login sarah@student.utm.my
open /courses/cp3courseparwar
click Quiz/tab_Quizzes
click Quiz/button_TakeQuiz
# Step 1: nothing answered yet
see Quiz/text_Answered
text Quiz/text_Answered 0 of 5 answered
text Quiz/text_Complete 0% complete
disabled Quiz/button_Previous
# Step 2: answer questions 1 to 4
for (int i = 1; i <= 4; i++) {
click Quiz/option_True
click Quiz/button_Next
}
text Quiz/text_Answered 4 of 5 answered
text Quiz/text_Complete 80% complete
# Step 3: question 5 has no answer so Submit must be off
disabled Quiz/button_SubmitQuiz
see Quiz/text_PleaseAnswerAll
shot
# Step 4: answer question 5 and Submit must be on
click Quiz/option_True
text Quiz/text_Answered 5 of 5 answered
text Quiz/text_Complete 100% complete
enabled Quiz/button_SubmitQuiz
# Step 5: submit, the quiz closes and the results show
press Quiz/button_SubmitQuiz
WebUI.verifyElementNotPresent(findTestObject('Quiz/button_SubmitQuiz'), 20)
wait 3
end'''),
        ('US-69_Study_plan_progress', 'US-69 | Parwar | positive | Expected: progress changes and message Task updated shows | Project 2: FAIL', '''
start
login sarah@student.utm.my
open /courses/cp3courseparwar
click Plan/tab_StudyPlans
click Plan/button_ViewPlan
# Step 1: a new plan is at 0%
see Plan/text_OverallProgress
text Plan/text_OverallProgress 0%
click Plan/button_Week1
# Step 2: tick 1 task out of 8
press Plan/checkbox_Week1Task1
~msg Plan/toast_TaskUpdated
~text Plan/text_OverallProgress 13%
~text Plan/text_WeekProgress 25%
# Step 3: tick the other 3 tasks of week 1
click Plan/checkbox_Week1Task2
wait 5
click Plan/checkbox_Week1Task3
wait 5
click Plan/checkbox_Week1Task4
wait 6
~text Plan/text_OverallProgress 50%
~text Plan/text_WeekProgress 100%
# Step 4: untick one task
click Plan/checkbox_Week1Task4
wait 6
~text Plan/text_OverallProgress 38%
~text Plan/text_WeekProgress 75%
end'''),
        ('US-43_Empty_chat_message', 'US-43 | Parwar | negative | Expected: a message with only spaces is not sent | Project 2: FAIL', '''
start
login sarah@student.utm.my
open /ai
WebUI.waitForElementVisible(findTestObject('Chat/input_Message'), 60)
wait 3
# Step 1: empty box, Send must be off
disabled Chat/button_Send
# Step 2: type 5 spaces and press Enter
WebUI.sendKeys(findTestObject('Chat/input_Message'), '     ')
WebUI.sendKeys(findTestObject('Chat/input_Message'), org.openqa.selenium.Keys.chord(org.openqa.selenium.Keys.ENTER))
# Check: no message may appear in the chat
wait 3
~nosee Chat/message_User
end'''),
    ],
}
for who, cases in C.items():
    links = ''
    for n, d, code in cases:
        tc(f'{who}/{n}', d, code)
        links += f'''   <testCaseLink>
      <guid>{gid("l/" + n)}</guid>
      <isReuseDriver>false</isReuseDriver>
      <isRun>true</isRun>
      <testCaseId>Test Cases/{who}/{n}</testCaseId>
   </testCaseLink>
'''
    w(f'Test Suites/{who}.ts', X + f'''<TestSuiteEntity>
   <description>Project 3 cases of {who}</description>
   <name>{who}</name>
   <tag></tag>
   <isRerun>false</isRerun>
   <mailRecipient></mailRecipient>
   <numberOfRerun>0</numberOfRerun>
   <pageLoadTimeout>60</pageLoadTimeout>
   <pageLoadTimeoutDefault>true</pageLoadTimeoutDefault>
   <rerunFailedTestCasesOnly>false</rerunFailedTestCasesOnly>
   <rerunImmediately>false</rerunImmediately>
   <testSuiteGuid>{gid("s/" + who)}</testSuiteGuid>
{links}</TestSuiteEntity>
''')

# every object used in a script must exist
used = set()
for r, _, fs in os.walk(os.path.join(K, 'Scripts')):
    for f in fs:
        with open(os.path.join(r, f)) as fh:
            used |= set(re.findall(r"findTestObject\('([^']+)'\)", fh.read()))
assert used <= set(OBJ), used - set(OBJ)
print('ok', len(OBJ), 'objects; unused:', set(OBJ) - used)
