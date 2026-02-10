 
 
# Fundamentals of Data Engineering 
## Table of Contents
Part I. Foundation & Building Blocks
	1. Data Engineering Described
	2. The Data Engineering Lifecycle
	3. Designing Good Data Architecture
	4. Choosing Technologies Across the Data Engineering Lifecycle

Part II. The Data Engineering Lifecycle in Depth
	5. Data Generation in Source Systems
	6. Storage
	7. Ingestion
	8. Queries, Modeling, & Transformation
	9. Serving Data for Analytics, Machine Learning, and  Reverse ETL

Part III. Security, Privacy, and the Future of Data Engineering
	10. Security and Privacy
	11. The Future of Data Engineering

A. Serialization and Compression Technical Details
B. Cloud Networking

## Chapter 1. Data Engineering Described

### What is Data Engineering?
- In short, a data engineer gets data, stores it, and prepares it for consumption by data scientists, analysts, and others.
- Data engineering is **the development, implementation, and maintenance of systems and processes that take in raw data and produce high-quality, consistent information that support downstream use cases**, such as analysis and machine learning. Data engineering is the intersection of **security, data management, DataOps, data architecture, orchestration, and software engineering**. A data engineer manages the data engineering lifecycle, beginning with getting data from source systems and ending with serving data for use cases, such as analysis or machine learning.

### The Data Engineering Lifecycle.
![[20250331_105123.jpg]]
The stages of the data engineering lifecycle are:
- Generation
- Storage
- Ingestion
- Transformation
- Serving

There are also undercurrents--critical ideas across the entire lifecycle--to consider:
- Security
- Data Management
- DataOps
- Data Architecture
- Orchestration
- Software Engineering

### Data Engineering and Data Science
![[20250331_113848.jpg]]

Data Engineering sits upstream from Data Science... They complement each other, but they are distinct. This means that data engineers provide the inputs used by data scientists, downstream from data engineering, who convert these inputs into something useful.

![[20250331_114223.jpg]]

This hierarchy shows where AI and Machine Learning sit in proximity to more "mundane" areas such as data movement/storage, collection, and infrastructure. Most of a Data Scientist's time, 70% to 80%, is spent to the bottom 3 parts of the hierarchy. The author of the article with the triangle, Rogati, argued that companies need to build a solid data foundation before tackling areas such as AI and ML. 

Data Engineering straddles the divide between getting data and getting value from data.

DATA FROM VARIOUS SOURCES ---> DATA ENGINEERING ---> DATA SCIENCE & ANALYTICS

### Data Engineering Skills & Activities
The skillset of a data engineer is defined by the "undercurrents" of the field: 
- Security, 
- Data Management, 
- DataOps, 
- data architecture, and 
- software engineering. 

This skillset requires an understanding of how to evaluate data tools and how they fit together across the data engineering lifecycle. It is also critical to know how data is produced in source systems and how analysts and data scientists will consume and create value after processing and curating data. A data engineer must constantly optimize along the axes:
- Cost
- Agility
- Scalability
- Simplicity
- Reuse
- Interoperability

Modern data engineers are most focused on balancing the simplest and most cost-effective, best-available services that deliver value to the business. The data engineer is expected to create agile data architectures that evolve as new trends emerge.

Data engineers do NOT directly build ML models, create reports or dashboards, perform data analysis, build key performance indicators (KPIs), or develop software applications. Yet, a data engineer should have a functional understanding of these areas to best be collaborative those concerned with those sort of things.

### Data Maturity & the Data Engineer
The level of data engineering complexity within a company depends a great deal on the company's data maturity. 

*Data Maturity* is the progression toward higher data utilization, capabilities, and integration across the organization. Data maturity is aged based on the way data is leveraged as a competitive advantage. 

The Data Maturity model depends on 3 stages:
1. Starting with Data
2. Scaling with Data
3. Leading with Data

#### Starting with Data
- The organization has a fuzzy, loosely defined set of goals or no goals for their digital infrastructure.
- Data architecture and infrastructure are in the very early stages of planning and development.
- Adoption in the organization is low or non-existent.
- The data team is small, often with a headcount in the single digits. The data engineer is the generalist and will typically play several other roles, like data scientist, software engineer, etc.
- The data engineer's goal is to move fast, get traction, and add value.
- Reports or analyses lack formal structure, and most requests for data are ad hoc.

It can be tempting to start ML at this stage but the main goal should be to create a data foundation and then proceed. At this stage, a data engineer should be focused on the following in organizations getting started with data:
- Get buy-in from key stakeholders, including executive management. Ideally, a data engineer should have a sponsor for critical initiatives to design and build a data architecture to support the company's goals.
- Define the right data architecture. This means determining business goals and the competitive advantage you're aiming to achieve with your data initiative. Work toward a data architecture that supports these goals. Chap 3 says more about "good" data architecture.
- Identify and audit data that will support key initiatives and operate within the data architecture you designed.
- Build a solid data foundation for future data analysts and data scientists to generate reports and models that provide competitive value. In the meantime, you may also have to generate these reports and models until this team is hired.
- Some tips for this phase:
	- Organizational willpower may wane if a lot of visible successes don't occur with data. Getting quick wins will establish the importance of data within the organization. Just keep in mind that quick wins will likely create technical debt. Have a plan to reduce this debt, as it will otherwise add friction for future deliveries.
	- Get out and talk to people, and avoid working in silos. We often see the data team working in a bubble, not communicating with people outside their departments and getting perspectives and feedvack from business stakeholders. The danger is you'll spend a lot of time working on things of little use to people.
	- Avoid undifferentiated heavy lifting. Don't box yourself in with unnecessary technical complexity. Use off-the-shelf, turnkey solutions wherever possible.
	- Build custom solutions and code only where this creates a competitive advantage.