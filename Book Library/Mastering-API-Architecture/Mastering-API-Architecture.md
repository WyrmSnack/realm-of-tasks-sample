# Mastering API Architecture

## Synopsis

Mastering API Architecture: Design, Operate, and Evolve API-Based Systems by James Gough, Daniel Bryant, and Matthew Auburn is a comprehensive guide to building and managing API-based systems. The book covers API design principles, testing strategies, API gateways, service mesh, deployment and release strategies, operational security, authentication and authorization, and evolutionary architecture patterns. It provides practical guidance for designing scalable, secure, and maintainable API architectures, with case studies and architectural decision records (ADRs) to help teams make informed choices about API infrastructure and patterns.

## Table of Contents

**Foreword**  xiii

**Preface**  xv

**Introduction**  xxiii

**PART I. DESIGNING, BUILDING, AND TESTING APIs**

**1. Design, Build, and Specify APIs**  3
- Case Study: Designing the Attendee API  3
- Introduction to REST  4
  - Introduction to REST and HTTP by Example  4
  - The Richardson Maturity Model  5
- Introduction to Remote Procedure Call (RPC) APIs  6
- A Brief Mention of GraphQL  7
- REST API Standards and Structure  8
  - Collections and Pagination  10
  - Filtering Collections  10
  - Error Handling  11
- ADR Guideline: Choosing an API Standard  12
- Specifying REST APIs Using OpenAPI  12
  - Practical Application of OpenAPI Specifications  13
  - Code Generation  13
  - OpenAPI Validation  13
  - Examples and Mocking  14
  - Detecting Changes  15
- API Versioning  15
  - Semantic Versioning  16
  - OpenAPI Specification and Versioning  16
- Implementing RPC with gRPC  18
- Modeling Exchanges and Choosing an API Format  20
  - High-Traffic Services  20
  - Large Exchange Payloads  20
  - HTTP/2 Performance Benefits  21
  - Vintage Formats  21
- Guideline: Modeling Exchanges  22
- Multiple Specifications  22
  - Does the Golden Specification Exist?  22
  - Challenges of Combined Specifications  23
- Summary  24

**2. Testing APIs**  27
- Conference System Scenario for This Chapter  28
- Testing Strategies  29
  - Test Quadrant  29
  - Test Pyramid  31
- ADR Guideline for Testing Strategies  34
- Contract Testing  34
  - Why Contract Testing Is Often Preferable  34
  - How a Contract Is Implemented  35
- ADR Guideline: Contract Testing  40
- API Component Testing  41
  - Contract Testing Versus Component Testing  42
  - Case Study: Component Test to Verify Behavior  42
- API Integration Testing  44
  - Using Stub Servers: Why and How  44
- ADR Guideline: Integration Testing  46
- Containerizing Test Components: Testcontainers  47
  - Case Study: Applying Testcontainers to Verify Integrations  47
- End-to-End Testing  49
  - Automating End-to-End Validation  49
  - Types of End-to-End Tests  50
- ADR Guideline: End-to-End Testing  51
- Summary  52

**PART II. API TRAFFIC MANAGEMENT**

**3. API Gateways: Ingress Traffic Management**  55
- Is an API Gateway the Only Solution?  55
- Guideline: Proxy, Load Balancer, or API Gateway  56
- Case Study: Exposing the Attendee Service to Consumers  57
- What Is an API Gateway?  58
- What Functionality Does an API Gateway Provide?  58
- Where Is an API Gateway Deployed?  59
- How Does an API Gateway Integrate with Other Technologies at the Edge?  60
- Why Use an API Gateway?  61
  - Reduce Coupling: Adapter/Facade Between Frontends and Backends  62
  - Simplify Consumption: Aggregating/Translating Backend Services  63
  - Protect APIs from Overuse and Abuse: Threat Detection and Mitigation  64
  - Understand How APIs Are Being Consumed: Observability  65
  - Manage APIs as Products: API Lifecycle Management  66
  - Monetize APIs: Account Management, Billing, and Payment  68
- A Modern History of API Gateways  68
  - 1990s Onward: Hardware Load Balancers  68
  - Early 2000s Onward: Software Load Balancers  69
  - Mid-2000s: Application Delivery Controllers (ADCs)  70
  - Early 2010s: First-Generation API Gateways  71
  - 2015 Onward: Second-Generation API Gateways  72
- Current API Gateway Taxonomy  73
  - Traditional Enterprise Gateways  73
  - Microservices/Micro Gateways  73
  - Service Mesh Gateways  74
- Comparing API Gateway Types  74
- Case Study: Evolving the Conference System Using an API Gateway  75
  - Installing Ambassador Edge Stack in Kubernetes  76
  - Configuring Mappings from URL Paths to Backend Services  77
  - Configuring Mappings Using Host-based Routing  78
- Deploying API Gateways: Understanding and Managing Failure  79
  - API Gateway as a Single Point of Failure  79
  - Detecting and Owning Problems  79
  - Resolving Incidents and Issues  80
  - Mitigating Risks  80
- Common API Gateway Implementation Pitfalls  81
  - API Gateway Loopback  81
  - API Gateway as an ESB  82
  - Turtles (API Gateways) All the Way Down  82
- Selecting an API Gateway  83
  - Identifying Requirements  83
  - Build Versus Buy  83
- ADR Guideline: Selecting an API Gateway  84
- Summary  85

**PART III. API OPERATIONS AND SECURITY**

**4. Service Mesh: Service-to-Service Traffic Management**  87
- Is Service Mesh the Only Solution?  87
- Guideline: Should You Adopt Service Mesh?  88
- Case Study: Extracting Sessions Functionality to a Service  88
- What Is Service Mesh?  90
- What Functionality Does a Service Mesh Provide?  92
- Where Is a Service Mesh Deployed?  93
- How Does a Service Mesh Integrate with Other Networking Technologies?  94
- Why Use a Service Mesh?  96
  - Fine-grained Control of Routing, Reliability, and Traffic Management  96
  - Provide Transparent Observability  99
  - Enforce Security: Transport Security, Authentication, and Authorization  100
  - Supporting Cross-Functional Communication Across Languages  100
  - Separating Ingress and Service-to-Service Traffic Management  101
- Evolution of Service Mesh  102
  - Early History and Motivations  103
  - Implementation Patterns  104
- Service Mesh Taxonomy  111
- Case Study: Using a Service Mesh for Routing, Observability, and Security  111
  - Routing with Istio  112
  - Observing Traffic with Linkerd  113
  - Network Segmentation with Consul  115
- Deploying a Service Mesh: Understanding and Managing Failure  118
  - Service Mesh as a Single Point of Failure  118
- Common Service Mesh Implementation Challenges  118
  - Service Mesh as ESB  118
  - Service Mesh as Gateway  119
  - Too Many Networking Layers  119
- Selecting a Service Mesh  119
  - Identifying Requirements  119
  - Build Versus Buy  120
- Checklist: Selecting a Service Mesh  120
- Summary  121

**5. Deploying and Releasing APIs**  125
- Separating Deployment and Release  126
- Case Study: Feature Flagging  126
- Traffic Management  128
- Case Study: Modeling Releases in the Conference System  129
- API Lifecycle  129
- Mapping Release Strategies to Lifecycle  130
- ADR Guideline: Separating Release from Deployment with Traffic Management and Feature Flags  131
- Release Strategies  131
  - Canary Releases  131
  - Traffic Mirroring  133
  - Blue-Green  134
- Case Study: Performing Rollouts with Argo Rollouts  135
- Monitoring for Success and Identifying Failure  139
  - Three Pillars of Observability  139
  - Important Metrics for APIs  140
  - Reading the Signals  141
- Application Decisions for Effective Software Releases  142
  - Response Caching  142
  - Application-Level Header Propagation  142
  - Logging to Assist Debugging  143
  - Considering an Opinionated Platform  143
- ADR Guideline: Opinionated Platforms  143
- Summary  144

**6. Operational Security: Threat Modeling for APIs**  145
- Case Study: Applying OWASP to the Attendee API  146
- The Risk of Not Securing External APIs  147
- Threat Modeling 101  148
- Thinking Like an Attacker  149
- How to Threat Model  150
  - Step 1: Identify Your Objectives  150
  - Step 2: Gather the Right Information  150
  - Step 3: Decompose the System  151
  - Step 4: Identify Threats—Taking This in Your STRIDE  151
  - Step 5: Evaluate Threat Risks  162
  - Step 6: Validation  165
- Summary  165

**7. API Authentication and Authorization**  167
- Authentication  167
  - End-User Authentication with Tokens  169
  - System-to-System Authentication  170
  - Why You Shouldn't Mix Keys and Users  171
- OAuth2  171
  - Authorization Server Role with API Interactions  172
  - JSON Web Tokens (JWT)  173
  - Terminology and Mechanisms of OAuth2 Grants  175
- ADR Guideline: Should I Consider Using OAuth2?  176
- Authorization Code Grant  177
- Refresh Tokens  181
- Client Credentials Grant  181
- Additional OAuth2 Grants  182
- ADR Guideline: Choosing Which OAuth2 Grants to Support  183
- OAuth2 Scopes  183
- Authorization Enforcement  185
- Introducing OIDC  186
- SAML 2.0  187
- Summary  188

**PART IV. EVOLUTIONARY ARCHITECTURE WITH APIs**

**8. Redesigning Applications to API-Driven Architectures**  191
- Why Use APIs to Evolve a System?  192
- Creating Useful Abstractions: Increasing Cohesion  192
- Clarifying Domain Boundaries: Promoting Loose Coupling  194
- Case Study: Establishing Attendee Domain Boundaries  194
- End State Architecture Options  195
  - Monolith  195
  - Service-Oriented Architecture (SOA)  196
  - Microservices  196
  - Functions  197
- Managing the Evolutionary Process  197
  - Determine Your Goals  197
  - Using Fitness Functions  198
  - Decomposing a System into Modules  199
  - Creating APIs as "Seams" for Extension  201
  - Identifying Change Leverage Points within a System  202
  - Continuous Delivery and Verification  202
- Architectural Patterns for Evolving Systems with APIs  202
  - Strangler Fig  203
  - Facade and Adapter  204
  - API Layer Cake  205
- Identifying Pain Points and Opportunities  205
  - Upgrade and Maintenance Issues  205
  - Performance Issues  206
  - Breaking Dependencies: Highly Coupled APIs  206
- Summary  207

**9. Using API Infrastructure to Evolve Toward Cloud Platforms**  209
- Case Study: Moving the Attendee Service to the Cloud  210
- Choosing a Cloud Migration Strategy  211
  - Retain or Revisit  211
  - Rehost  212
  - Replatform  213
  - Repurchase  213
  - Refactor/Re-architect  213
  - Retire  214
- Case Study: Replatforming the Attendee Service to the Cloud  214
- Role of API Management  215
- North-South Versus East-West: Blurring Lines of Traffic Management  216
  - Start at the Edge and Work Inward  216
  - Crossing Boundaries: Routing Across Networks  217
- From Zonal Architecture to Zero Trust  217
  - Getting in the Zone  217
  - Trust No One and Verify  219
  - Role of Service Mesh in Zero Trust Architectures  220
- Summary  223

**10. Wrap-up**  225
- Case Study: A Look Back on Your Journey  225
- APIs, Conway's Law, and Your Organization  232
- Understanding Decision Types  233
- Preparing for the Future  233
  - Async Communication  234
  - HTTP/3  234
  - Platform-based Mesh  234
- What's Next: How to Keep Learning About API Architecture  235
  - Continually Honing the Fundamentals  235
  - Keeping Up-to-Date with Industry News  235
  - Radars, Quadrants, and Trend Reports  236
  - Learning About Best Practices and Use Cases  236
  - Learning by Doing  237
  - Learning by Teaching  237

**Index**  239
