<!-- converted from Corob_CRM_Project_Overview_v4.docx -->

1. Project Overview
The Corob CRM & Service Analytics Portal is an internal web-based application developed for Corob's service and operations team. It provides a centralised platform to track preventive maintenance schedules, monitor service calls, manage machine installations, evaluate engineer performance, and handle machine ownership records. The portal is designed to give management clear, real-time visibility into field operations without the need for manual spreadsheets.
The system supports three distinct user roles — Admin, Corob Employee, and Customer — each with their own level of access and a tailored view of the data relevant to them.
2. User Roles & Access Levels
| Role | Description |
| --- | --- |
| Admin | Has full access to all sections of the portal. Responsible for managing user accounts, uploading data files, refreshing the system cache, and overseeing all operational data. |
| Corob Employee | Has access to all analytics dashboards and operational tools. Can view service calls, preventive maintenance records, installation data, engineer performance metrics, machine ownership details, and the point table scoring system. |
| Customer | Has restricted, read-only access limited to their own company's preventive maintenance data. Customers can view PM schedules and download PM reports relevant to their account only. |

3. Dashboards & Pages Reference
The table below lists every page and dashboard available in the portal, the roles that can access each one, its purpose, and its current status.
| Page / Dashboard | Accessible To | Function & Purpose | Status |
| --- | --- | --- | --- |
| Login | All users | Secure sign-in page. Authenticates users and directs them to the appropriate section based on their role. Includes protection against repeated failed login attempts. | Complete |
| Service Calls Dashboard (Focus Mode) | Corob Employee, Admin | Displays a detailed breakdown of all service calls raised across customer sites. Tracks call resolution, engineer workload, and quota compliance. | Complete |
| Preventive Maintenance (PM) Dashboard | Corob Employee, Admin, Customer | Shows the status of all preventive maintenance visits — scheduled, completed, and pending. Provides a quarterly breakdown by company and machine. | Complete |
| PM Report Print / Export | Corob Employee, Admin, Customer | Allows users to generate and download official PM service reports in PDF format for sharing with customers as formal service documentation. | Complete |
| Installation Dashboard | Corob Employee, Admin | Tracks all machine installation and commissioning activities. Displays engineer-wise split between local and upcountry visits and monthly trends. | Complete |
| Engineer Utilization Dashboard | Corob Employee, Admin | Provides a cross-domain performance view for each engineer, showing quota compliance across PM visits, service calls, and installations. | Complete |
| Point Table | Corob Employee, Admin | A monthly performance scoring system for engineers. Awards points across categories such as service calls, PM completion, installations, and complaint management. | Work in Progress |
| Machine Ownership | Corob Employee, Admin | Maintains a register of which engineer is responsible for each machine. Supports assigning, transferring ownership, bulk importing, and viewing assignment history. | Complete |
| Upload Data | Admin only | Provides a secure interface for the Admin to upload Excel data files that populate the portal's dashboards. | Complete |
| Customer PM Dashboard | Customer | A simplified PM overview for customers. Shows their own PM schedule, engineer remarks, and service history only. | Complete |
| Unauthorised Access Page | Auto-redirect | Displayed when a user attempts to access a page beyond their permission level. Redirects them back to their permitted area. | Complete |

4. Security & Data Integrity
The portal has been built with the following safeguards to protect company data and ensure reliable access:
- Role-based access control ensures that each user only sees data relevant to their role. Customers are strictly isolated to their own company's records.
- Login protection is in place to block automated or repeated failed sign-in attempts, preventing unauthorised access to accounts.
- All data transfers between the browser and the server are secured. PDF report generation is restricted to prevent misuse of the export feature.
- The system maintains a full audit trail of significant actions, such as data uploads and ownership transfers, allowing the team to trace changes if needed.
5. Current Status Summary
| Area | Status |
| --- | --- |
| Application Development | Complete |
| All Dashboards & Pages | Complete (Point Table: Work in Progress) |
| Security Implementation | Complete |
| Server & Database Connection | Pending — IT Team Support Required |
| Live Testing | Pending — To be performed after server connection |
Note
The connection to the main server and database is remaining. Will require support of the IT team to get it done and after the connection, I will perform testing on the site once more after it goes live.