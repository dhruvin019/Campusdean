# All page content. Facts come from campusdean.com. Numbers in "kpi"/"rows" are sample data for the screen previews.
IC={
'adm':'M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8M19 8v6M22 11h-6',
'att':'M9 11l3 3L22 4M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11',
'fee':'M6 4h12M6 9h12M6 4c6 0 8 2 8 5s-3 5-8 5l7 6',
'exam':'M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M8 13h8M8 17h8',
'time':'M3 6h18v15H3zM3 10h18M8 2v4M16 2v4',
'bus':'M4 16V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v10M4 16h16v3H4zM4 11h16M7 19v2M17 19v2',
'staff':'M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8',
'msg':'M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z',
'stu':'M2 9l10-5 10 5-10 5zM6 11v5c3 3 9 3 12 0v-5M22 9v6',
'rep':'M3 3v18h18M7 15l4-4 3 3 5-6','acc':'M3 6h18v13H3zM3 10h18M7 15h4',
'lib':'M4 19V5a2 2 0 0 1 2-2h14v18H6a2 2 0 0 1 0-4h14',
'inv':'M3 8l9-5 9 5v8l-9 5-9-5zM3 8l9 5 9-5M12 13v8',
'host':'M3 21V9l9-6 9 6v12M9 21v-7h6v7M2 21h20','live':'M3 6h12v12H3zM15 11l6-4v10l-6-4',
'app':'M7 2h10a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1zM11 18h2',
'finger':'M12 11v3c0 3-1 5-2 7M8 20c1-2 1-4 1-9a3 3 0 0 1 6 0v3c0 2 0 4-1 6M5 17c1-2 1-3 1-6a6 6 0 0 1 12 0v4',
'omr':'M4 3h16v18H4zM8 8h.01M12 8h.01M16 8h.01M8 12h.01M12 12h.01M16 12h.01M8 16h.01M12 16h.01M16 16h.01'}

def M(slug,ic,name,h1,tag,short,lead,feats,high,kpi,rows,rel,group):
    return dict(slug=slug,ic=ic,name=name,h1=h1,tag=tag,short=short,lead=lead,feats=feats,high=high,kpi=kpi,rows=rows,rel=rel,group=group)
A,S,O,P='Academics','Students and admissions','Office and operations','Mobile apps'
MODS=[
M('admission-management','adm','Admission Process','Online student admission management system','Online admission',
 'Create new registrations from anywhere, at any time, with less paper to print, store and process.',
 'Take an applicant from first enquiry to enrolled student in one secure, cloud-based system. Families apply online, and the office handles walk-in enquiries in the same place.',
 ['Online submission of application forms','Upload of required documents','Easy follow-up on student enquiries','Secure collection of admission fees','Automatic student merit lists','Entrance exams and results','Instant admission and offer letters','One-step transfer to school records','Manual entry for walk-in enquiries'],
 [('From enquiry to enrolment','Applications, document checks, follow-ups and special notes stay on one record, so nothing is lost between desks.'),
  ('Payment at application','Applicants can pay by credit or debit card, net banking or digital wallet.'),
  ('Ready for the next step','Once a student is selected, their details move into the student database without being typed again.')],
 [('Enquiries','412'),('Applications','286'),('Admitted','174')],[('Nursery',88),('Class 1',74),('Class 6',61),('Class 11',93)],['student-management','fee-collection','reports','parent-app'],S),
M('student-management','stu','Student Details','Student management system','Complete student lifecycle',
 'One secure student database, from admission and registration to enrolment.',
 'Keep every student profile, contact, academic record and document in one central database, connected to admissions, fees, transport and the library.',
 ['Student ID card generation','Automatic GR numbers','Complete alumni list','Search by name, roll number or class','Student health records','Behaviour and discipline records','Student transport details','A wide range of student reports','Data across multiple campuses'],
 [('One profile, every department','Fees, exams, transport and library all read from the same student record.'),
  ('Health and safety','Store immunisations, allergies and medical history for quick reference when it matters.'),
  ('Protected data','Role-based access keeps sensitive student information with the people who need it.')],
 [('Students','1,399'),('New this year','174'),('Alumni','3,260')],[('Primary',82),('Middle',71),('Secondary',64),('Higher secondary',48)],['admission-management','student-attendance','examination-management','fee-collection'],S),
M('fee-collection','fee','Fee Collection','Online school fee collection software','Integrated payment gateways',
 'Safe, quick and paperless collection with customisable fee setup and simple receipts.',
 'Collect, track and reconcile school fees in one system. Parents pay from home by UPI, net banking, card or wallet, and the receipt is saved automatically.',
 ['Fee receipts and bank slips','SMS and in-app fee reminders','Daily fee collection reports','Bank reconciliation reports','Bounced cheque reports','Individual fee concessions','Miscellaneous fee collection','Cash and cheque payments','Monthly and yearly totals'],
 [('Shorter queues','Parents see dues and pay through the app or web instead of visiting the school.'),
  ('Fewer errors','Instant digital receipts replace the handwritten book and are stored in the system.'),
  ('Clear picture of dues','View paid, due and overdue fees by school, class or division.')],
 [('Collected (Nov)','₹12,48,500'),('Pending','₹4,86,200'),('Receipts','1,086')],[('Tuition',86),('Transport',72),('Exam',94),('Activity',58)],['accounting','parent-app','school-transport','bulk-notification'],O),
M('student-attendance','att','Student Attendance','Student attendance management system','Biometric and RFID ready',
 'A simple attendance process with multiple reports and notifications to parents.',
 'Replace registers and spreadsheets. Teachers mark attendance in a few taps, or let face recognition, fingerprint and RFID devices record it for you.',
 ['Face recognition, fingerprint and RFID','Marking from the Teacher App','Daily or subject-wise attendance','In and out times','Automatic monthly register','Daily present and absent reports','Attendance trends and patterns','Student, class and subject reports','Real-time alerts to parents'],
 [('Parents know straight away','When a student is marked absent, a notification goes to the parent or guardian.'),
  ('Works outside the classroom','Teachers can take attendance on a phone or tablet during trips and outdoor activities.'),
  ('Early support','Reports highlight frequent absence, so staff can step in sooner.')],
 [('Present today','94.2%'),('Absent','81'),('Alerts sent','81')],[('6-A',96),('7-B',92),('8-B',88),('10-A',98)],['teacher-app','parent-app','reports','bulk-notification'],A),
M('examination-management','exam','Examination Management','Examination management system','Instant report cards',
 'Seamless marks entry that saves time and reduces manual errors.',
 'Plan exams, enter marks and publish results in one place, for any exam format and school board.',
 ['Hall ticket generation','Exam date, duration and passing marks','Question paper generation and printing','Marks entry from the Teacher App','Instant results after marks entry','Customisable CCE results','Annual, board, internal and external exams','Formative and summative exams','Result alerts in the app'],
 [('Marks entered once','The same entry feeds results, report cards and performance analysis.'),
  ('Everyone sees the timetable','The exam schedule is shared with students and parents as soon as it is ready.'),
  ('Better decisions','Performance analytics show where a class or student needs attention.')],
 [('Exams planned','24'),('Marks entered','8,394'),('Pass rate','96.4%')],[('Maths',78),('Science',82),('English',71),('Hindi',80)],['reports','timetable','teacher-app','student-management'],A),
M('reports','rep','Reports','Report cards and school reports','Data-driven decisions',
 'Analyse student and staff data for better decisions across the school.',
 'Create report cards in your own format, plus the day-to-day reports your office needs, from data that is already in the system.',
 ['CBSE, ICSE, state board or custom formats','Custom report card templates','Merit list and percentile rank reports','Bulk bonafide certificates','Yearly, monthly and weekly attendance','Fee collection and due fee reports','Salary and staff attendance reports','Teacher timetable reports','Bulk fee receipt printing'],
 [('Your format, your grading','Set the template, grading scale and branding to match school policy.'),
  ('Share digitally','Send report cards to parents without printing a copy for each student.'),
  ('PF in the required format','Generate the PF report in the government-specified format.')],
 [('Report cards','1,399'),('Reports run','312'),('Certificates','146')],[('Attendance',92),('Fees',84),('Results',88),('Staff',69)],['examination-management','student-attendance','hr-management','fee-collection'],A),
M('school-transport','bus','School Transport','School transportation management system','Bus tracking for parents',
 'Route-based transport fees linked to the fees module, plus vehicle and bus staff records.',
 'Know where every bus is. GPS tracking, route planning and driver records work together, and parents follow the bus in their app.',
 ['Real-time vehicle location','Route updates in the Parent App','Transport alerts to parents','Fees calculated by stop','Route-based fee collection','Vehicle, driver and conductor records','Maintenance schedules','Geofencing and route alerts','Transport reports'],
 [('Safer journeys','Administrators are alerted if a bus leaves its planned route.'),
  ('Smarter routes','Plan routes around student locations, stops and bus capacity to cut time and cost.'),
  ('Linked to fees','Transport charges flow into the fees module automatically.')],
 [('Buses','14'),('Students on board','486'),('Stops','92')],[('Route 1',91),('Route 6',84),('Route 9',67),('Route 12',78)],['fee-collection','parent-app','student-management','bulk-notification'],O),
M('timetable','time','Time Table Design','Timetable management system','Automated and manual',
 'Automated and manual timetable creation with fewer scheduling errors.',
 'Build a conflict-free timetable for every class and teacher, then share it straight to the apps.',
 ['Conflict-free scheduling','Class-wise timetables','Teacher workload management','Simple proxy management','Lecture and break periods','Period duration tracking','Printable and shareable timetables','Mobile-friendly view','Real-time app integration'],
 [('Hours saved each term','Automation replaces the wall chart and repeated corrections.'),
  ('Cover for absent teachers','Assign a proxy quickly and keep the class running.'),
  ('Useful insight','See class distribution, teacher workload and room use.')],
 [('Classes','42'),('Periods a week','1,680'),('Conflicts','0')],[('Mon',94),('Tue',91),('Wed',88),('Thu',92)],['teacher-app','examination-management','live-classroom','hr-management'],A),
M('bulk-notification','msg','Bulk Notification / Email','Bulk SMS, notification and email','Real-time alerts',
 'Keep parents, teachers and staff informed about events and announcements.',
 'Send one message to one parent or the whole school, by app notification, SMS or email, now or on a schedule.',
 ['SMS, email and app notifications','Scheduled messages','Groups for staff, students and parents','Ready-made templates','Voice SMS option','Automatic fee due and paid messages','Birthday wishes','Delivery log and status','Meeting, result and absence notices'],
 [('No more lost circulars','Notices reach parents directly instead of depending on a diary note.'),
  ('Write once','Save common messages as templates and reuse them.'),
  ('Know who received it','Check the delivery status of every SMS.')],
 [('Sent this month','18,420'),('Delivered','98.6%'),('Templates','36')],[('Fee reminders',86),('Attendance',92),('Events',64),('Results',73)],['parent-app','student-attendance','fee-collection','teacher-app'],O),
M('accounting','acc','Account Management','School accounting software','Finance',
 'Accurate financial records, expense tracking and budget allocation.',
 'Fees, expenses, budgets and salaries in one set of books, designed for educational institutions.',
 ['Automatic sync with fee collection','Expense and income tracking','Multiple payment modes','Bank reconciliation','Voucher and invoice management','Instalment and late fee setup','Detailed financial reports','Role-based access','Multi-branch support'],
 [('Always up to date','Fee receipts appear in the accounts without a second entry.'),
  ('Visual reports','Charts and budget analysis are available in the Management App.'),
  ('Grows with you','Suited to a single school or a large group with several campuses.')],
 [('Income','₹18,64,200'),('Expenses','₹11,32,750'),('Vouchers','248')],[('Salaries',74),('Transport',42),('Supplies',28),('Maintenance',35)],['fee-collection','hr-management','inventory-management','management-app'],O),
M('hr-management','staff','HR Management','School HR management system','Employee records',
 'Manage personnel data, automate HR processes and maintain employee records.',
 'Look after staff from joining to retirement: attendance, leave, payroll, compliance and appraisals.',
 ['Online punch and leave application','Shift and holiday setup','Custom salary heads','Payslip generation and download','Loans and salary advances','Income tax and Provident Fund','Appraisals and scorecards','Employee transfers','Staff documents and contracts'],
 [('Payroll from attendance','Payslips are based on attendance, leave and salary structure.'),
  ('Self-service for staff','Staff apply for leave and download payslips themselves.'),
  ('Timely reminders','Get prompts for probation, appraisals and compliance reports.')],
 [('Staff','86'),('On leave','4'),('Payslips','86')],[('Teaching',93),('Admin',88),('Transport',81),('Support',85)],['accounting','biometric','management-app','reports'],O),
M('library-management','lib','Library Management','School library management system','Book circulation',
 'Manage library resources and track book circulation.',
 'Catalogue books, magazines and journals, issue them in seconds and always know what is due back.',
 ['Barcode integration','Unique ID for each book','ISBN-based data entry','Issue and return dates','Due book details','Late return fines','Rack and shelf details','Reminders for overdue books','Accessories issued with books'],
 [('Find any book fast','Search by number, title or author and see how many copies are available.'),
  ('Fewer missing books','Automatic reminders go to readers who are late.'),
  ('For any library size','Cloud records are available from anywhere.')],
 [('Books','12,840'),('Issued','936'),('Overdue','42')],[('Fiction',68),('Science',54),('Reference',37),('Journals',29)],['student-management','bulk-notification','inventory-management','reports'],O),
M('inventory-management','inv','Inventory Management','School inventory management system','Stock control',
 'Manage and control the stock your institution depends on.',
 'Track stationery, furniture and supplies from purchase order to classroom, and avoid both shortages and overstocking.',
 ['Purchase orders','Item-wise stock tracking','Low and excess stock alerts','Vendor details and history','Goods received log','Stock issued log','Damaged goods and replacements','Reorder levels','Bill copies and order history'],
 [('Order at the right time','Set reorder levels and get alerted before an item runs out.'),
  ('Less waste','See where supplies are being overused.'),
  ('Continuity','Stock records stay available when the storekeeper is on leave.')],
 [('Items','1,248'),('Orders','37'),('Low stock','9')],[('Stationery',76),('Furniture',91),('Lab supplies',48),('Sports',63)],['accounting','library-management','hostel-management','reports'],O),
M('hostel-management','host','Hostel Management','School hostel management software','Multiple hostels',
 'Keep one or several hostels, and the students in them, organised.',
 'Manage rooms, beds, wardens and hostel assets from one system, and give students an organised home away from home.',
 ['Multiple hostels in one system','Floors, rooms and beds','Room and bed allocation','Warden records','Room transfers each year','Billing and charges','Hostel asset records','Meal lists','Complaint and query handling'],
 [('Quick allocation','Assign beds for a new academic year without duplicate lists.'),
  ('Full occupancy view','See which rooms are free in every hostel.'),
  ('Stay in touch','Message hostel students and staff directly.')],
 [('Beds','320'),('Occupied','287'),('Rooms','96')],[('Hostel A',94),('Hostel B',88),('Hostel C',79)],['student-management','fee-collection','inventory-management','bulk-notification'],O),
M('live-classroom','live','Live Classroom','Live virtual classroom','Remote learning',
 'Conduct live classes and interact with students in real time.',
 'Bring the classroom online with live video, chat and shared resources, synced to the school timetable.',
 ['Live video and audio','Class chat','Live or self-paced lessons','Mobile, tablet and computer access','Progress tracking','Custom learning paths','Videos, PDFs, assignments and links','Authorised access only','Attendance and engagement reports'],
 [('Learning continues anywhere','Students join from home and ask questions as they would in class.'),
  ('Recorded for revision','Server-side recording lets students go back over a lesson.'),
  ('On the timetable','Live classes appear alongside the regular schedule.')],
 [('Live classes','18'),('Students joined','642'),('Resources','284')],[('Maths',92),('Science',87),('English',83),('Social Studies',79)],['timetable','teacher-app','student-attendance','parent-app'],A),
M('management-app','app','Management App','School management mobile app','For trustees and administrators',
 'Real-time school data for trustees and administrators, anytime, anywhere.',
 'See the whole school from your phone: strength, admissions, fees, staff and leave, across every branch.',
 ['Real-time overview of school data','Fee dues by school, class or division','Yearly, monthly and weekly collection','Student strength by class and gender','Branch-wise admissions and enquiries','Student and staff profiles','Department-wise staff strength','Staff leave data','Multiple branches in one app'],
 [('Decide on the move','Key figures are available even when you are away from campus.'),
  ('All branches together','Fee and admission records from every location are consolidated.'),
  ('Closer to daily operations','Trustees can review progress without waiting for a monthly report.')],
 [('Students','1,399'),('Today\'s fees','₹84,500'),('Branches','3')],[('Main campus',94),('City branch',89),('West branch',91)],['teacher-app','parent-app','accounting','reports'],P),
M('teacher-app','app','Teacher App','School teacher mobile app','For teachers',
 'Attendance, homework, marks and messages from a teacher\'s phone.',
 'Give teachers their time back. Attendance, homework, marks and leave are handled in one app for Android and iOS.',
 ['Daily or subject-wise attendance','Assignments and homework','Study material sharing','Marks and grade entry','Report card generation','Student leave requests','Push notifications','Lesson plans','Multi-language support'],
 [('Less admin','Routine paperwork is done in a few taps between lessons.'),
  ('Reach the whole class','Message every student and parent at once.'),
  ('In sync','Everything entered in the app updates the school ERP.')],
 [('Classes today','5'),('Homework set','12'),('Marks entered','186')],[('7-A',95),('7-B',92),('8-A',97)],['parent-app','management-app','student-attendance','examination-management'],P),
M('parent-app','app','Parent App','School parent mobile app','For parents',
 'Attendance, homework, results and fees for every child in one app.',
 'Keep parents close to school life with daily attendance, homework, results, fees and notices on their phone.',
 ['Real-time attendance','Homework and classwork updates','Results and report cards','Online fee payment and history','Daily timetable','Holiday and event calendar','Student leave application','Photo gallery','Multiple children in one app'],
 [('No surprises','Alerts arrive for absences, exams and fee due dates.'),
  ('Two-way communication','Parents can contact teachers and school staff easily.'),
  ('One app per family','Move between your children\'s profiles easily.')],
 [('Attendance','96%'),('Fee due','₹8,500'),('Homework','3')],[('Maths',88),('Science',82),('English',79)],['teacher-app','management-app','fee-collection','school-transport'],P),
]
PRODS=[
M('bulk-sms','msg','Bulk SMS Service','Bulk SMS service for schools','Smart and affordable',
 'Smart bulk SMS at an affordable price, integrated with the school ERP.',
 'Reach every parent and employee at the same moment, straight from the ERP, without printing a single notice.',
 ['Alerts to parents and employees','Event and activity reminders','Built-in templates','Messages in different languages','Scheduled SMS and email','Flexible contact management','Merge or split groups','Due fee notifications','Secure contact data'],
 [('Immediate','Everyone receives the same information at the same time.'),('Economical','Save the paper, printing and staff time of a circular.'),('Trusted','Parents get correct information on time.')],
 [('Contacts','2,640'),('Sent today','1,186'),('Scheduled','8')],[('Parents',94),('Teachers',98),('Staff',91)],['bulk-notification','parent-app','student-attendance','fee-collection'],'p'),
M('biometric','finger','Biometric System','Biometric attendance system','Fingerprint, face and RFID',
 'A complete attendance solution for students and staff.',
 'Capture attendance by fingerprint, face recognition or RFID card, with daily, weekly and monthly reports ready when you need them.',
 ['Fingerprint and facial recognition','Contactless RFID cards','Individual and group reports','Working hours for employees','Break duration tracking','Links with online fee payment','Reports for salary processing','Tamper-resistant records','Easy to use and cost-effective'],
 [('Secure','Biometric check-in prevents attendance being marked for someone else.'),('Quick','RFID gives students and staff a contactless check-in.'),('Payroll ready','Attendance reports feed straight into salary processing.')],
 [('Check-ins','1,404'),('Staff present','82'),('Devices','6')],[('Fingerprint',72),('Face',54),('RFID',88)],['student-attendance','hr-management','reports','bulk-sms'],'p'),
M('omr-software','omr','OMR Software','OMR sheet checking software','For objective tests and surveys',
 'Check objective tests and surveys automatically with a scanner.',
 'Scan and evaluate multiple-choice answer sheets in bulk, with results by subject or topic.',
 ['Automatic sheet scanning','Large test groups','Results by subject or topic','Print results in any format','Editable master answer sheet','Add or cancel questions','Surveys and feedback forms','Easy installation','Low running cost'],
 [('Save checking time','Check many test papers in one go.'),('Consistent marking','The same answer key is applied to every sheet.'),('More than exams','Use it for surveys, feedback and evaluations too.')],
 [('Sheets scanned','2,480'),('Questions','100'),('Tests','16')],[('Physics',74),('Chemistry',69),('Biology',81)],['examination-management','reports','teacher-app','biometric'],'p')]

TESTI=[
('CAMPUSDEAN is user-friendly and manages daily school routines easily. Taking student attendance and creating school timetables are very easy.','Panchamrut International School'),
('Our communication has become reliable and instantaneous with the Best School ERP CAMPUSDEAN.','Adarsh Vidyalaya, Lunawada'),
('We will get the most up-to-date information about our school at our fingertip through the CAMPUSDEAN MIS App.','Anand Niketan, Sughad'),
('It is exceptionally user-friendly. We are satisfied with the customer care facility with on-site training and support.','Navarchna Gurukul School, Kalol'),
('From managing bulk data to improving the collaboration between parents and teachers, the school management system handles every process efficiently.','Swastik Shaikshnik Sankul, Palanpur')]

CLIENTS='''P P Savani School|Abrama, Surat
Arpan International School|Vastral, Ahmedabad
Amba School|Adalaj, Gandhinagar
Excellent International School|Hanspura, Ahmedabad
Jain Yuvak Mandal|Zanda Chowk, Vapi
Panchamrut International School|Nikol, Ahmedabad
Swami Vivekanand Schools|Juna Diwa, Ankleshwar
Radiant School Of Science|Sargasan, Gandhinagar
Sanskar Bharti High School|Gita Nagar, Vapi
Swastik School|Palanpur, Banaskantha
Amity School|Dahej Bypass, Bharuch
Eklavya School|Vastral, Ahmedabad
Global Mission Int. School|Sanskardham, Ahmedabad
Infant Jesus School|Indore, Madhya Pradesh
Jaydev English School|Kon Gaon, Mumbai
National School|Bhagdawada, Valsad
Mother Of Hope School|Ashadham, Vapi
Nalanda School|Ghatlodiya, Ahmedabad
Shri Krishna Arts College|Lakhani, Banaskantha
The School Of Science|Palanpur, Banaskantha
UniqYou International School|Idar, Sabarkantha
Brilliant Vidhyalay|Katargam, Surat
Sattva International School|Singarwa, Ahmedabad
Swaminararayan Vidhyalaya|Dabhel, Daman
Shree Ved International School|Sector 25, Gandhinagar
Adarsh Vidhya School|Deesa, Banaskantha
Angels School|Deesa, Banaskantha
Nandlal Bhuta School|Shihor, Bhavnagar
Panchtirth Vidhyalay|Naroda, Ahmedabad
Sheth M B School|Pethapur, Gandhinagar
Silver Bells School|Bapunagar, Ahmedabad
Arpan Vidhya Sankul|Vastral, Ahmedabad
Banas Sainik School|Palanpur, Banaskantha
Laxman Gyanpith School|Sanskardham, Ahmedabad
Lions College|Lakhani, Banaskantha
Vimla Vidyalaya|Gadh, Banaskantha
Doon School|New Maninagar, Ahmedabad
Green Valley School|Lekawada, Gandhinagar
Nishan Vidhyalay|Ranip, Ahmedabad
Sarv Vidhyalay|Kadi, Mehsana
St. Joseph School|Karvad, Vapi
Askari Universal School|Kanodar, Banaskantha
DAM Mehta School|Juna Deesa, Banaskantha
St. Mary's School|Chanod, Vapi
St. Anns School|Gurukul, Ahmedabad
Vishwabharti School|Shahpur, Ahmedabad
Adarsh Education Campus|Napa, Anand
Anant School Of Excellence|Sanskardham, Ahmedabad
Applewood School|Visnagar, Mehsana
Hiramani School|Chharodi, Ahmedabad
L P Savani Group Of Schools|Varachha, Surat
P P Savani Group Of Schools|Surat
VKV Group Of Schools|Assam
VKV Group Of Schools|Arunachal Pradesh
Kautilya International School|Vinzol, Ahmedabad
N M Balwa High School|Pirojpura, Banaskantha
St Paul's School|Palanpur, Banaskantha
Vivekanand Nursing College|Vastral, Ahmedabad
Vinay Vidhyamandir|Gola, Banaskantha
Vidhyakunj School|Adajan, Surat
Tapovan International School|Kheralu, Mehsana
Jay Ambe International School|Bholav, Bharuch
Mauni International School|Utran, Surat
Samarpan Public School|Sector 28, Gandhinagar
St. Francis School|Chala, Vapi
Ultra Vision Group Of Schools|Meghani Baug, Surendranagar
Ramakrishna Mission School|Uripok, Imphal
Winsome Flora High School|Mumbra, Mumbai
Zen Group Of Schools|Padra, Vadodara
Adarsh School|Venkateshwara Nagar, Dhoraji
Adarsh School|Lunawada, Mahisagar
Anand Niketan School|Bhadaj, Ahmedabad
IDP Group Of Schools|Ghatlodiya, Ahmedabad'''.replace('Swaminararayan','Swaminarayan').split('\n')

FAQ=[
('What is CAMPUSDEAN?','CAMPUSDEAN is a cloud-based school management software (school ERP) developed by Unnati Informatics LLP, Ahmedabad. It brings student information, academics, finance and communication into a single platform.'),
('Who can use it?','Schools, colleges, tuition classes, academies and other educational institutions, from a single campus to a group with several branches.'),
('Can I try it before buying?','Yes. You can request a free demo and try CAMPUSDEAN ERP free for 1 month.'),
('Which mobile apps are included?','There are three apps: a Management App for trustees and administrators, a Teacher App and a Parent App. Parents with more than one child can see them all in one app.'),
('How can parents pay fees?','Parents can pay online by UPI, net banking, card or wallet. The school can also record cash and cheque payments in the same system.'),
('Does attendance work with biometric devices?','Yes. CAMPUSDEAN integrates with fingerprint, face recognition and RFID devices. Teachers can also mark attendance in the Teacher App.'),
('Which report card formats are supported?','CBSE, ICSE, state board and custom formats. Templates, grading systems and branding can be changed to suit your school.'),
('Can it manage more than one branch?','Yes. Student, fee and admission data from multiple campuses can be viewed together, including in the Management App.'),
('Is our data secure?','Data is stored on a secure cloud platform, and role-based access limits sensitive information to the right people.'),
('Can it be customised for our school?','Yes. CAMPUSDEAN is fully customisable to the needs of each institution.'),
('How do I get support?','Call support on <a href="tel:+917574865271">+91 75748 65271</a> or email <a href="mailto:info@campusdean.com">info@campusdean.com</a>, Monday to Saturday, 9:00 a.m. to 6:00 p.m.')]

JOBS=[
('UI/UX Designer and Developer','2 to 5 years','Full-time','Design and build intuitive web and mobile interfaces, from wireframes and prototypes to polished, responsive screens.',['UI/UX design and development','Figma, Sketch, Adobe XD or InVision','HTML, CSS and Bootstrap','User research and usability testing','Basic JavaScript or jQuery is a plus']),
('MVC .NET Developer','1 to 2 years','Full-time, Ahmedabad','Develop, support and enhance web applications in a .NET MVC environment, with guidance from senior developers.',['ASP.NET MVC and Web API','SQL Server','JavaScript and jQuery','Debugging and improving existing code','Understanding functional specifications']),
('ERP Software Support','1 to 4 years, freshers can also apply','Full-time, Ahmedabad','Help schools get the most from CAMPUSDEAN through technical support, troubleshooting and training.',['Support by phone, email and ticket','Clear written and verbal communication','Microsoft Office and ERP software','Testing updates and reporting bugs','Software training is provided'])]
