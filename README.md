<p align="center">
  <a href="https://sammo.vercel.app"><img src="assets/header.svg" width="900" alt="I build systems. Then I try to break them. Nazmus Salehin Sammo, IT Manager and AI Engineer in Melbourne."></a>
</p>

<p align="center">
  <a href="https://sammo.vercel.app"><img src="assets/website.svg" alt="See my website"></a>
  <a href="https://www.linkedin.com/in/nsammo"><img src="assets/linkedin.svg" alt="LinkedIn"></a>
  <a href="mailto:nsalehin2002@gmail.com"><img src="assets/email.svg" alt="Email me"></a>
</p>

# Hi, I'm Sammo.

I'm IT Manager at TITAN Higher Education in Melbourne. I work out what people need, build it in Azure and Microsoft 365, add AI where it earns its place and lock the whole thing down. That takes in cloud, identity, security, student systems and the public website, and I design and build as well as run it.

Day to day, I decide how staff and students sign in, which system holds the right copy of a record and what software may change without approval. If a few plain rules will do the job, I leave AI out. When a model does make the call, anything it isn't sure about goes to a person.

I joined in July 2026 as AI & Systems Engineer and became IT Manager four months later. In that time I launched the public website and led both the move of 234 accounts to new Microsoft 365 sign-ins and the retirement of an inherited server room. Before TITAN I built document AI that raised the share of files needing no manual review from 60% to 90%. I also built a student platform as its only developer.

My other big job is research. The internet has to replace much of the cryptography it runs on before a quantum computer can break it, and I hunt for what could go wrong on the way. Digital signatures are how your browser checks it has reached the right website and how a bank can check that a payment message is genuine. A large quantum computer could forge the ones in use today. New ones designed to resist it already exist, but the switch will take years, and servers will have to handle old and new side by side until it's done.

That's the part I test. My co-authors and I attack our own test servers to see how an attacker could use a slow new signature to tie them up, and we work out how to stop it. We simulate payments by the million to see whether the new signatures are quick enough for instant transfers. I also check whether the tests behind AI agents and quantum models hold up, because an unfair test can make a model look better or worse than it is. Two papers are published and three more accepted, all as first author, and my Master of ICT Research at Melbourne Institute of Technology is due in 2027.

## Certifications

<img src="assets/chips/ai-500-multi-agent-ai-solutions-expert.svg" alt="AI-500 Multi-Agent AI Solutions Expert"> <img src="assets/chips/az-305-azure-solutions-architect-expert.svg" alt="AZ-305 Azure Solutions Architect Expert"> <img src="assets/chips/ab-100-agentic-ai-business-solutions-architect.svg" alt="AB-100 Agentic AI Business Solutions Architect"> <img src="assets/chips/ai-103-ai-apps-and-agents-developer-associate.svg" alt="AI-103 AI Apps and Agents Developer Associate"> <img src="assets/chips/az-104-azure-administrator-associate.svg" alt="AZ-104 Azure Administrator Associate"> <img src="assets/chips/ccna-cisco-certified-network-associate.svg" alt="CCNA Cisco Certified Network Associate">

## What I've built

Most of this code is private because it belongs to the organisations I built it for. There's more about each one on [my website](https://sammo.vercel.app).

<p align="center">
  <a href="https://sammo.vercel.app/project/student-systems-integration"><img src="assets/cards/student-systems.svg" width="410" alt="Connecting student records, Moodle and Microsoft 365. It's built to record every change before sending it and hold anything uncertain for a person. So far only the hourly read-only check is live. Python and Microsoft Graph."></a>
  <a href="https://sammo.vercel.app/project/document-pipeline"><img src="assets/cards/document-pipeline.svg" width="410" alt="Document extraction that knows when to ask. Delivered. It sorts PDFs, pulls out the fields and sends uncertain files to a reviewer. Files needing no manual review rose from 60% to 90%. Azure AI Document Intelligence."></a>
  <a href="https://sammo.vercel.app/project/tilt"><img src="assets/cards/tilt.svg" width="410" alt="Tilt, a student lead platform on Azure. Live. Students ask questions, advisors answer and an AI assistant passes complaints and refunds to a person. I was the only developer. .NET 9, Next.js and Terraform."></a>
  <a href="https://sammo.vercel.app/project/education-crm"><img src="assets/cards/crm.svg" width="410" alt="A CRM that replaced a firm's spreadsheets. In production. Built with one other engineer. I did the commission engine, the document readers, most of the front end and the AWS hosting. .NET, Next.js and AWS."></a>
  <a href="https://sammo.vercel.app/project/invoice-checker"><img src="assets/cards/invoice-checker.svg" width="410" alt="An invoice checker where the AI can't approve. Demo. An agent gathers the order, the delivery record and the policy, then ordinary code makes the decision. All the data is invented. Microsoft Foundry and MCP."></a>
  <a href="https://sammo.vercel.app/project/pqcanary"><img src="assets/cards/pqcanary.svg" width="410" alt="pqcanary, which finds cryptography at risk. Prototype. It checks code, servers and DNS for cryptography a quantum computer could break, then gives a letter grade. It isn't released yet. Python and CycloneDX."></a>
</p>

**[See the rest of my projects](https://sammo.vercel.app/projects)**

## What I've found out

I'm first author on two journal papers and three accepted conference papers.

**An attacker can make a server do the slow kind of signing.** In [Cryptographic DoS Amplification in Hybrid Post-Quantum Deployments](https://doi.org/10.3390/electronics15153250) (*Electronics*, July 2026) my co-authors and I measured what that costs on five processors.

<p align="center">
  <a href="https://doi.org/10.3390/electronics15153250"><img src="assets/signatures.svg" width="640" alt="Bar chart comparing the median time to make one SLH-DSA-SHA2-128s signature with one ECDSA P-256 signature on the same machine, from Table A1 of the paper. AWS Graviton3 14,272 times, Apple M3 Max 12,255 times, Intel Ice Lake 4,389 times, Intel Cascade Lake 4,165 times and AMD EPYC Milan 3,904 times."></a>
</p>

**Some quantum results come from the comparison, not the computer.** [Two Methodological Pitfalls in Matched-Parameter Quantum–Classical Benchmarking](https://doi.org/10.3390/electronics15204723) (*Electronics*, October 2026) sets small quantum circuits against ordinary neural networks of about the same size. It shows two ways that comparison can mislead you.

**Accepted for February 2027**

- *Auditing Communication and Observation Boundaries in LLM Collusion Benchmarks*, AISC 2027
- *Persistent Post-Quantum TLS Commitments across Failed and Overlapping Handshakes*, ICETE 2027
- *Testing Hybrid TLS Policy Across Terminating Gateways*, ICETE 2027

There's also a [preprint](https://arxiv.org/abs/2605.02276) that simulates post-quantum signatures on Australia's New Payments Platform. **[More about my research](https://sammo.vercel.app/research)**

## Code you can open

| Repository | What's in it |
|---|---|
| [quantum-hybrid-sbert](https://github.com/Salehin-Sammo/quantum-hybrid-sbert) | Code and saved results for the quantum benchmarking paper. You can recompute its numbers without a GPU. |
| [agent-collusion-audit](https://github.com/Salehin-Sammo/agent-collusion-audit) | An offline audit of two benchmarks for AI agents that collude. The main check makes no model calls. |
| [BioMRC](https://github.com/Salehin-Sammo/BioMRC) | My 2023 undergraduate research, training BERT to answer questions from clinical guidelines. |
| [Data-Visualization](https://github.com/Salehin-Sammo/Data-Visualization) | Maps and flow charts of Australian migration in D3.js, made with a classmate. [Try the demo](https://salehin-sammo.github.io/Data-Visualization/). |

## What I work with

**Microsoft 365, identity and support**<br>
<img src="assets/chips/microsoft-365.svg" alt="Microsoft 365"> <img src="assets/chips/entra-id.svg" alt="Entra ID"> <img src="assets/chips/microsoft-graph.svg" alt="Microsoft Graph"> <img src="assets/chips/intune.svg" alt="Intune"> <img src="assets/chips/powershell.svg" alt="PowerShell"> <img src="assets/chips/jira-service-management.svg" alt="Jira Service Management">

**AI agents and document AI**<br>
<img src="assets/chips/microsoft-foundry.svg" alt="Microsoft Foundry"> <img src="assets/chips/azure-openai.svg" alt="Azure OpenAI"> <img src="assets/chips/azure-ai-search.svg" alt="Azure AI Search"> <img src="assets/chips/document-intelligence.svg" alt="Document Intelligence"> <img src="assets/chips/mcp.svg" alt="MCP"> <img src="assets/chips/rag.svg" alt="RAG">

**Languages, web and data**<br>
<img src="assets/chips/python.svg" alt="Python"> <img src="assets/chips/typescript.svg" alt="TypeScript"> <img src="assets/chips/dotnet-9.svg" alt=".NET 9"> <img src="assets/chips/next-js.svg" alt="Next.js"> <img src="assets/chips/postgresql.svg" alt="PostgreSQL">

**Cloud and releases**<br>
<img src="assets/chips/azure.svg" alt="Azure"> <img src="assets/chips/aws.svg" alt="AWS"> <img src="assets/chips/terraform.svg" alt="Terraform"> <img src="assets/chips/docker.svg" alt="Docker"> <img src="assets/chips/cloudflare.svg" alt="Cloudflare">

**Security research**<br>
<img src="assets/chips/post-quantum-cryptography.svg" alt="Post-quantum cryptography"> <img src="assets/chips/tamarin.svg" alt="Tamarin">
