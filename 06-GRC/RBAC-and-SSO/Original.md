# Original coursework: RBAC and Single Sign-On Control Standard

ITEC 312 group project; proposed policy derived from the original team design

Role-Based Access Control (RBAC) and Single Sign-On (SSO)
Makayla Atherton, Ahmad Barakat, Alejandra Garcia, Braxton McCarty, Andrew Pierce
Group #3 | ITEC 312 - Emerging Technologies in Cybersecurity
Tyler Schunk

Table of Contents
Page 3 - Role Based Access Control Plan
Page 7 - Single Sign-On
Page 9 - References
Page 10 - Student Contributions

Role Based Access Control Plan
Purpose and Importance
Big Tire Transport implements Role-Based Access Control (RBAC) to enhance security measures while streamlining access management and minimizing administrative tasks. Access Control Lists (ACLs) to handle access permissions at Big Tire have become complex to manage as the organization expanded following the merger. Big Tire can establish roles based on job functions using RBAC to assign access permissions tailored to those roles. This method strengthens confidentiality by restricting employee access to only essential information systems required for job functions, diminishing data breach possibilities. RBAC improves data integrity by minimizing unauthorized changes while increasing system availability through correct user access permissions, preventing operational disruptions. IT staff will experience reduced administrative complexity because RBAC eliminates the requirement to manage individual user access, which streamlines user provisioning and access control.
Description of the Technology
The RBAC access control framework enables permissions to be assigned to specific roles, which users can then inherit. Users receive organizational permissions that correspond to their assigned roles. RBAC’s essential elements are roles, permissions, role assignments, role hierarchy, and separation of duties. Job functions establish roles, such as driver, dispatcher, and IT administrator. Organizations benefit from simpler access control management because permissions are assigned to roles instead of individual users. Role assignment grants permissions to users according to their job
roles, while role hierarchy enables roles to inherit permissions from other roles, thereby streamlining management. Separating duties prevents conflicts of interest and minimizes fraud risk by distributing control over essential systems among multiple users. The driver role accesses delivery schedules and navigation tools, whereas the dispatcher manages driver schedules and route optimization software. Managers obtain access to employee records and financial reports, while IT administrators maintain access to network and system configurations. The structured permission system guarantees uniform application, which advances security and operational efficiency.
Advantages of RBAC over ACLs
RBAC provides a more dynamic means to limit access than using ACLs. Admins must manually give each user permission with ACLs, which can be time-consuming and result in errors. RBAC simplifies matters by placing users into established roles with established permission. This approach reduces admin work, maintains permission levels, and brings in new employees faster. RBAC also enhances security by adhering to the principle of least privilege, with each user accessing just what he or she needs to do his or her job.
How RBAC Minimizes Risks to Privacy, Accuracy, and Accessibility
RBAC helps to improve security by deterring unauthorized access to sensitive information and keeps such information hidden. It discourages opportunities for inside threats and accidental release by managing access in terms of roles. It keeps information to be reliable because it can be modified by those who have permission to do so, thus reducing opportunities for errors or malicious modification. RBAC also keeps effective operation of systems by facilitating easy access control and discourages granting additional privileges that may lead to system failure or security violation.
High-Level Implementation Steps
1. Find User Roles – Identify business job titles such as IT Administrator, HR Manager, Accountant, Sales Representative, and Driver.
2. Decide Role Permissions – Allocate each role with appropriate permission according to what they do using minimum privilege principle.
3. Use RBAC in Systems – Configure the company's information systems, such as Active Directory and cloud applications, to utilize RBAC rules.
4. Test and Verify – Deliver to customers what they require without delivering more than they can pay for.
5. Watch and remain connected – Monitor points of access, perform regular checks, and shift job locations when required. By using RBAC, Big Tire Transport can improve security, simplify access management, and reduce administrators' workload in alignment with industry best practices.

Scheme for RBAC Roles
Role
	Permissions
	Description
	Admin
	Read, write, delete
	Full access
	Manager
	Read, write
	Modify data but not delete
	Editor
	Read, write
	Modify data but not delete
	Viewer
	Read
	View-only access

Proposed Schedule
Weeks 1-2
	Project initiation, team assignment, and development of project timeline and
budget.
	Weeks 3-6
	Conduct site visits and complete asset
inventory
	Weeks 7-8
	Identify and document threats and vulnerabilities
	Weeks 9-10
	Assess risks, prioritize, and develop mitigation strategies
	Weeks 11-12
	Compile and review the assessment report
	Weeks 13-14
	Develop implementation plans and establish monitoring process
	Week 15
	Finalize and submit the risk assessment report to the CIO

Single Sign-On  
Purpose and Importance 
Single Sign-On (SSO) allows a user to log on to a system and gain access to other resources with one initial login. Single Sign-On eliminates the need to remember multiple passwords and reduces the need for an administrator to manage various accounts. SSO simplifies the authentication process and allows for improved user experience and productivity while enhancing security. SSO is important as a user will be required to only memorize one set of credentials. SSO will also make it easier to grant, monitor, and revoke user access across multiple applications. This would lead to more time for other tasks for IT professionals.  
Description of Technology 
Single Sign-On is a technology that combines several application login screens into one. A user only has to enter their login credentials one time on a single page to access all of their applications. SSO has two components: the user and the SSO software. When a user logs into their organization’s network with their username and password, the integrated SSO software will generate a digital token. This token essentially represents one key for many applications. Modern SSO solutions often integrate with Multi-Factor Authentication (MFA) to add an extra layer of security.  

Recommendation  
Implementing SSO at Big Tire is feasible but will require the following requirements. Headquarters can immediately accommodate SSO as they have fairly new equipment and have newer software and hardware. Non-headquarters locations will need to upgrade their hardware and software for seamless integration. SSO integration will address their recent security incidents by centralizing and fortifying authentication. It is recommended to add multi-factor authentication along with SSO. Due to Big Tire’s infrastructure and business needs, I would recommend a cloud-based SSO. I would recommend immediately implementing SSO at headquarters as this location will be the fastest and easiest to implement. Then extend it to other locations and upgrade their software and hardware. This will minimize complications across the company.  

References
[1]  M. Chapple, Access Control and Identity Management, 3rd ed., eBook, Burlington, MA: Jones & Bartlett Learning, 2021  
[2] Cisco News. What is Single Sign-On [Online]. Available: Single Sign-On (SSO): What Is It, Best Practices | Duo Security  
[3] Cloud Flare. What is SSO? | How single sign-on works [Online]. Available: (What is SSO? | How single sign-on works | Cloudflare 

Student Contributions

Student
	Contributions
	Braxton McCarty
	RBAC: Purpose & Importance, Description
	Andrew Pierce
	RBAC: Advantages, Risk minimization, High level implementation
	Makayla Atherton
	RBAC: Scheme for roles, Related projects, Proposed schedule
	Alejandra Garcia
	Single Sign-On: Purpose & Importance, Description, Feasibility
	Ahmad Barakat
	Team submissions, Final paper editing, Final submission
