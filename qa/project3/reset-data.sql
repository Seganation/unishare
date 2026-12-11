-- Puts back the starting data of the 12 Project 3 cases. Safe to run any time (local test database only).
BEGIN;
DELETE FROM "Course" WHERE id LIKE 'cp3course%' OR title IN ('SECJ3343 Software Quality Assurance','SECJ3343 SQA');
DELETE FROM "Article" WHERE title='Intro to Boundary Value Analysis';
-- Rawa (US-1, US-4): David owns the course, Lisa is not invited yet
INSERT INTO "Course"(id,title,description,color,"createdBy","updatedAt")
 SELECT 'cp3courserawa01','SECJ3343 Software Quality Assurance','Test design techniques and TestLink','#a855f7',id,now() FROM "User" WHERE email='david@student.utm.my';
-- Karoz (US-144): Emily owns the course with 4 resources
INSERT INTO "Course"(id,title,description,color,"createdBy","updatedAt")
 SELECT 'cp3coursekaroz1','SECJ3343 Software Quality Assurance','Test design techniques and TestLink','#a855f7',id,now() FROM "User" WHERE email='emily@student.utm.my';
INSERT INTO "Resource"(id,title,type,"courseId","updatedAt") VALUES
 ('cp3res00000001','Assignments','ASSIGNMENT','cp3coursekaroz1',now()),('cp3res00000002','Tasks','TASK','cp3coursekaroz1',now()),
 ('cp3res00000003','Content','CONTENT','cp3coursekaroz1',now()),('cp3res00000004','Notes','NOTES','cp3coursekaroz1',now());
-- Parwar (US-59, US-69): Sarah owns a course with a 5 question quiz and a plan of 2 weeks x 4 tasks
INSERT INTO "Course"(id,title,description,color,"createdBy","updatedAt")
 SELECT 'cp3courseparwar','SQA Revision','Quiz and study plan for testing','#3b82f6',id,now() FROM "User" WHERE email='sarah@student.utm.my';
INSERT INTO "AiQuiz"(id,title,description,"courseId","userId",prompt,"updatedAt")
 SELECT 'cp3quiz000001','BVA Quiz','5 questions about BVA','cp3courseparwar',id,'test data',now() FROM "User" WHERE email='sarah@student.utm.my';
INSERT INTO "AiQuizQuestion"(id,"quizId",question,type,options,"correctAnswer",explanation,"order")
 SELECT 'cp3question00'||n,'cp3quiz000001',q,'TRUE_FALSE','["True","False"]'::jsonb,a,'From chapter 6',n
 FROM (VALUES (0,'BVA tests values at the edges of a range','True'),(1,'The boundary of 1 to 100 includes 100','True'),(2,'EP and BVA are white box techniques','False'),(3,'101 is an invalid value for a range of 1 to 100','True'),(4,'BVA replaces all other testing','False')) v(n,q,a);
INSERT INTO "AiStudyPlan"(id,title,description,"courseId","userId",prompt,"updatedAt")
 SELECT 'cp3plan000001','SQA Study Plan','2 weeks with 4 tasks each','cp3courseparwar',id,'test data',now() FROM "User" WHERE email='sarah@student.utm.my';
INSERT INTO "AiStudyPlanWeek"(id,"studyPlanId","weekNumber",title) VALUES
 ('cp3week0000001','cp3plan000001',1,'Week 1: Test design'),('cp3week0000002','cp3plan000001',2,'Week 2: Test tools');
INSERT INTO "AiStudyPlanTask"(id,"weekId",title,"estimatedMinutes","order")
 SELECT 'cp3task'||w||'0000'||t,'cp3week000000'||w,'Week '||w||' task '||t,30,t FROM generate_series(1,2) w, generate_series(1,4) t;
COMMIT;
