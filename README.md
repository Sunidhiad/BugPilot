# BugPilot

# 🛡️ BugPilot
### Python-Powered Bug Bounty Automation & Web Application Security Assessment Framework

<p align="center">
  <b>Automate reconnaissance. Discover attack surfaces. Prioritize vulnerabilities. Hunt smarter.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Platform-Cross--Platform-success" />
  <img src="https://img.shields.io/badge/Interface-CLI-black" />
  <img src="https://img.shields.io/badge/Status-In%20Development-orange" />
  <img src="https://img.shields.io/badge/Security-Authorized%20Testing-red" />
</p>

---

## 📌 Overview

**BugPilot** is an advanced, modular Python-based framework designed to automate repetitive tasks involved in bug bounty hunting and web application penetration testing.

Security researchers often spend a significant amount of time performing repetitive reconnaissance, collecting subdomains, identifying live hosts, discovering endpoints, extracting JavaScript routes, analyzing parameters and organizing potential security findings.

BugPilot aims to streamline this workflow through an integrated command-line interface that combines reconnaissance, endpoint intelligence, controlled security checks, vulnerability prioritization and automated reporting.

Rather than simply executing existing security tools, BugPilot focuses on correlating their outputs, eliminating duplicate results, identifying interesting attack surfaces and generating actionable testing opportunities for security researchers.

**The objective is simple: Reduce repetitive manual work and help penetration testers spend more time investigating actual security weaknesses.**

---

## 🎯 Project Objectives

- Automate repetitive bug bounty reconnaissance workflows.
- Discover and organize external attack surfaces.
- Identify interesting API endpoints and URL parameters.
- Extract additional attack-surface information from JavaScript files.
- Identify potential security misconfigurations.
- Prioritize endpoints for manual vulnerability testing.
- Integrate popular reconnaissance and security testing tools.
- Maintain historical reconnaissance data.
- Generate structured security assessment reports.

---

## ✨ Core Features

### 1. Scope Management & Validation

A scope management engine designed to ensure that reconnaissance and security assessment activities remain within explicitly authorized boundaries.

**Features:**
- Import target scope from text files.
- Support exact domains and wildcard subdomains.
- Configure excluded domains and assets.
- Validate discovered assets against authorized scope.
- Prevent requests to out-of-scope destinations.
- Validate redirects before following them.
- Apply configurable request limits and rate controls.

### 2. Automated Reconnaissance

Automate the initial attack-surface discovery process.

**Features:**
- Subdomain enumeration.
- DNS record resolution.
- Live host detection.
- Port and service discovery.
- Technology fingerprinting.
- Historical URL collection.
- Result aggregation and deduplication.

**Planned integrations:**
- Subfinder
- Nmap
- Certificate Transparency sources
- Wayback Machine CDX API

### 3. Web Crawler & Endpoint Discovery

Discover application routes and potentially interesting entry points.

**Features:**
- Asynchronous web crawling.
- Internal link extraction.
- URL and parameter collection.
- API endpoint discovery.
- Form and input field extraction.
- HTTP method identification.
- Authentication-related endpoint classification.
- Duplicate endpoint removal.

Example discovered endpoints:

```text
/api/v1/users?id=10
/api/v1/profile
/api/v1/orders?order_id=100
/api/v1/upload
/auth/login
/auth/reset-password
/redirect?url=
```

### 4. JavaScript Intelligence

JavaScript files can expose useful information about an application's attack surface.

BugPilot aims to automate JavaScript analysis and identify additional testing opportunities.

**Features:**
- JavaScript file collection.
- API route extraction.
- URL and endpoint discovery.
- Internal and development endpoint identification.
- Detection of potentially exposed credentials and configuration values.
- Pattern-based secret detection with sensitive-value redaction.
- Correlation of extracted routes with discovered assets.

### 5. Parameter Intelligence

Automatically classify URL parameters according to their potential relevance during security testing.

| Parameter patterns | Suggested testing category |
|---|---|
| `id`, `user_id` | IDOR / Authorization |
| `redirect`, `return_url` | Open Redirect |
| `url`, `callback` | SSRF / Redirect Review |
| `file`, `path` | File Access / Path Traversal |
| `search`, `query` | Injection Testing |
| `role`, `permission` | Authorization |
| `token`, `key` | Sensitive Data Handling |

The classification engine generates testing suggestions rather than treating parameter names as evidence of vulnerabilities.

### 6. Security Assessment Engine

A collection of controlled, non-destructive checks for identifying potential web application security misconfigurations.

**Planned checks:**
- Missing HTTP security headers.
- Insecure cookie attributes.
- CORS configuration weaknesses.
- Exposed directory listings.
- Publicly accessible sensitive-looking files.
- Information disclosure indicators.
- TLS configuration observations.
- Unexpected HTTP methods.

Additional testing modules may be introduced as separately configurable checks.

### 7. Vulnerability Intelligence & Prioritization

Collect, correlate and organize reconnaissance observations to help researchers focus on high-value testing opportunities.

**Features:**
- Endpoint classification.
- Parameter-based categorization.
- Finding deduplication.
- Risk-based prioritization.
- Evidence correlation.
- Testing checklist generation.
- False-positive management.
- Manual verification tracking.

BugPilot distinguishes between potential findings and confirmed vulnerabilities. Manual validation remains essential.

### 8. Burp Suite Integration

Integrate existing penetration testing workflows by importing Burp Suite traffic exports.

**Planned capabilities:**
- Import Burp Suite XML exports.
- Parse HTTP requests and responses.
- Extract URLs, parameters and headers.
- Identify interesting endpoints.
- Organize HTTP traffic.
- Associate observations with assessment findings.

### 9. Evidence & Finding Management

Maintain a structured record of discovered security observations.

Each finding can contain:

- Finding title.
- Target asset.
- Affected endpoint.
- Parameter information.
- Vulnerability category.
- Priority.
- Evidence references.
- Reproduction notes.
- Discovery timestamp.
- Verification status.
- Remediation recommendations.

**Finding statuses:**

```text
NEW
NEEDS_MANUAL_REVIEW
CONFIRMED
FALSE_POSITIVE
DUPLICATE
REMEDIATED
```

### 10. Reconnaissance Diff Engine

Compare previous reconnaissance results with new scans.

**Features:**
- Newly discovered subdomains.
- Newly discovered endpoints.
- Newly collected JavaScript files.
- Changed HTTP security configurations.
- Removed or unresponsive assets.
- Historical attack-surface comparison.

This helps researchers identify changes without repeating the entire manual review process.

### 11. Automated Reporting

Generate structured reports containing:

- Assessment overview.
- Authorized scope.
- Reconnaissance summary.
- Discovered assets.
- Endpoint inventory.
- Security observations.
- Confirmed vulnerabilities.
- Evidence references.
- Risk prioritization.
- Remediation recommendations.

**Planned export formats:**
- HTML
- JSON
- Markdown

---

## 🏗️ Architecture

BugPilot follows a modular architecture in which individual engines perform specific tasks and share normalized results through a central orchestration layer.

```text
                    ┌──────────────────────┐
                    │     CLI Interface    │
                    │     Typer + Rich     │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │   Scope Management   │
                    │   ScopeGuard Engine  │
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
       ┌──────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐
       │ Recon Engine│  │ Web Crawler │  │ JS Analysis │
       └──────┬──────┘  └──────┬──────┘  └──────┬──────┘
              │                │                │
              └────────────────┼────────────────┘
                               │
                    ┌──────────▼───────────┐
                    │  Security Assessment │
                    │       Engine         │
                    └──────────┬───────────┘
                               │
                    ┌──────────▼───────────┐
                    │ Intelligence Engine  │
                    │ Classification       │
                    │ Prioritization       │
                    │ Deduplication        │
                    └──────────┬───────────┘
                               │
                  ┌────────────┴────────────┐
                  │                         │
          ┌───────▼────────┐       ┌────────▼────────┐
          │ Evidence Store │       │ Report Generator│
          └───────┬────────┘       └────────┬────────┘
                  │                         │
                  └────────────┬────────────┘
                               │
                    ┌──────────▼───────────┐
                    │   SQLite Database   │
                    │  Scan History       │
                    └──────────────────────┘
```

---

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core development |
| Typer | Command-line interface |
| Rich | Terminal output |
| asyncio | Asynchronous operations |
| HTTPX | HTTP communication |
| dnspython | DNS resolution |
| BeautifulSoup4 | HTML parsing |
| Playwright | Browser-based crawling |
| Pydantic | Data validation |
| SQLAlchemy | Database management |
| SQLite | Persistent storage |
| PyYAML | Configuration management |
| pytest | Automated testing |
| Ruff | Code quality and formatting |
| mypy | Static type checking |

### External Tool Integrations

| Tool | Purpose |
|---|---|
| Subfinder | Subdomain discovery |
| Nmap | Port and service discovery |
| Katana | Web crawling |
| Nuclei | Controlled vulnerability checks |
| Burp Suite | HTTP traffic analysis |

External tools are integrated through independent adapters wherever possible.

---

## 📁 Project Structure

```text
bugpilot/
│
├── configs/
├── examples/
│
├── src/
│   └── bugpilot/
│       ├── core/
│       ├── scope/
│       ├── recon/
│       ├── crawler/
│       ├── javascript/
│       ├── assessment/
│       ├── intelligence/
│       ├── integrations/
│       ├── storage/
│       ├── findings/
│       ├── reporting/
│       └── utils/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── docs/
│   ├── architecture.md
│   ├── installation.md
│   ├── usage.md
│   └── security.md
│
├── scripts/
│
├── README.md
├── pyproject.toml
├── requirements-dev.txt
├── .gitignore
└── LICENSE
```

---

## ⚙️ Installation

**Prerequisites**

- Python 3.12 or newer.
- Git.
- Nmap (optional, for port scanning).
- Subfinder (optional, for subdomain enumeration).
- Other external tools depending on enabled integrations.

**Clone the repository:**

```bash
git clone https://github.com/YOUR_USERNAME/bugpilot.git

cd bugpilot
```

**Create a virtual environment:**

Windows:

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv venv

source venv/bin/activate
```

**Install dependencies:**

```bash
pip install -e ".[dev]"
```

> Installation and command examples will be updated as the implementation progresses.

---

## 🚀 Usage

BugPilot is designed around a command-based workflow.

### Initialize a project

```bash
bugpilot init example-program
```

### Import authorized scope

```bash
bugpilot scope import scope.txt
```

### Validate scope

```bash
bugpilot scope validate
```

### Run reconnaissance

```bash
bugpilot recon --target example.com
```

### Discover endpoints

```bash
bugpilot crawl --target example.com
```

### Analyze JavaScript files

```bash
bugpilot js-analyze --target example.com
```

### Analyze parameters

```bash
bugpilot analyze --target example.com
```

### Run controlled security checks

```bash
bugpilot assess --target example.com
```

### View findings

```bash
bugpilot findings --priority high
```

### Generate reports

```bash
bugpilot report --format html
```

**Note:** These commands describe the planned interface and will become available as the corresponding modules are implemented.

---

## 🗺️ Development Roadmap

BugPilot is being developed incrementally, with an emphasis on modularity, reliability, scope enforcement and practical usability.

### Phase 1 — Foundation & Scope Management
- [ ] Python package initialization.
- [ ] CLI implementation.
- [ ] Configuration management.
- [ ] Scope import and validation.
- [ ] Exclusion handling.
- [ ] Rate limiting and request controls.
- [ ] SQLite database initialization.

### Phase 2 — Automated Reconnaissance
- [ ] Subdomain enumeration.
- [ ] DNS resolution.
- [ ] Live host detection.
- [ ] Port scanning integration.
- [ ] Technology fingerprinting.
- [ ] Historical URL collection.

### Phase 3 — Web Discovery
- [ ] Asynchronous crawler.
- [ ] URL extraction.
- [ ] Parameter extraction.
- [ ] API endpoint discovery.
- [ ] Form and input discovery.
- [ ] JavaScript collection.

### Phase 4 — Security Intelligence
- [ ] JavaScript endpoint extraction.
- [ ] Sensitive-pattern detection.
- [ ] Parameter classification.
- [ ] HTTP security-header checks.
- [ ] Cookie security checks.
- [ ] CORS analysis.
- [ ] Finding prioritization.
- [ ] Deduplication.

### Phase 5 — Integrations & Reporting
- [ ] Burp Suite XML importer.
- [ ] Nmap integration.
- [ ] Subfinder integration.
- [ ] Controlled Nuclei integration.
- [ ] Evidence management.
- [ ] Reconnaissance comparison.
- [ ] HTML report generation.
- [ ] JSON and Markdown exports.

### Phase 6 — Testing & Release
- [ ] Unit tests.
- [ ] Integration tests.
- [ ] Scope enforcement tests.
- [ ] Error-handling improvements.
- [ ] Documentation.
- [ ] GitHub Actions CI.
- [ ] Demonstration environment.
- [ ] BugPilot v1.0 release.

---

## 🧪 Testing Environment

BugPilot should be validated against intentionally vulnerable applications and controlled testing environments.

Recommended platforms:

- [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/)
- [OWASP crAPI](https://github.com/OWASP/crAPI)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)

Testing should include:

- Scope validation and exclusion handling.
- Out-of-scope redirect prevention.
- DNS resolution accuracy.
- Endpoint extraction accuracy.
- Duplicate detection.
- Parameter classification.
- Security-check validation.
- Evidence persistence.
- Historical scan comparisons.

---

## 🔐 Security & Responsible Usage

BugPilot is intended exclusively for authorized cybersecurity research, penetration testing and security assessments.

Users are responsible for obtaining explicit authorization before scanning or assessing any target.

The framework is designed with safety controls, including:

- Explicit scope configuration.
- Out-of-scope asset exclusion.
- Redirect destination validation.
- Request throttling.
- Configurable timeouts.
- Controlled assessment checks.
- Sensitive data redaction.
- Evidence management.

BugPilot does not treat automated detection results as confirmed vulnerabilities. Security findings must be manually validated before reporting.

Do not use this project to access unauthorized systems, disrupt services, exploit third-party applications or collect private information.

---

## 💡 Future Enhancements

Potential future development directions include:

- Advanced endpoint correlation.
- Smarter authentication and authorization testing workflows.
- Additional API security analysis.
- Custom assessment plugins.
- Improved JavaScript analysis.
- Advanced reconnaissance scheduling.
- Configurable testing profiles.
- Integration with additional vulnerability intelligence sources.
- Enhanced finding confidence scoring.

---

## 👨‍💻 Project Author

**Developed by:** Sunidhi Adhikari

**Focus Areas:**
- Web Application Security
- Vulnerability Assessment & Penetration Testing
- Bug Bounty Research
- Python Security Automation
- Application Security

**GitHub:** [YOUR_GITHUB_PROFILE](https://github.com/YOUR_USERNAME)

---

## ⭐ Contributing

Contributions, feature suggestions, bug reports and improvements are welcome.

To contribute:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Add or update relevant tests.
5. Submit a pull request.

Please follow the project's coding standards and responsible security testing guidelines.

---

## 📜 License

This project is intended to be distributed under the MIT License. See [LICENSE](LICENSE) for details.

---

<p align="center">
  <b>BugPilot — Spend less time on repetitive reconnaissance. Spend more time finding vulnerabilities.</b>
</p>
