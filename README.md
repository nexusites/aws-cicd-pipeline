# CI/CD Pipeline on AWS

[![AWS Free Tier](https://img.shields.io/badge/AWS-Free%20Tier-orange?logo=amazon-aws)](https://aws.amazon.com/free) ![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python) ![IaC](https://img.shields.io/badge/IaC-CloudFormation-blueviolet)

A complete continuous integration and delivery pipeline built entirely on AWS with CodePipeline and CodeBuild, using GitHub as the source. Every push to the main branch automatically pulls the code, runs the test suite, and packages the build artifact. The whole pipeline is defined as Infrastructure as Code in a single CloudFormation template.

## Why This Project

The earlier projects in this portfolio use GitHub Actions for CI/CD. This one shows the same idea built with native AWS services - the setup most companies running on AWS actually use. It demonstrates familiarity with CodePipeline, CodeBuild, IAM roles, artifact stores, and source connections.

## Architecture

```mermaid
graph LR
    Dev["Developer"] -->|git push| GH["GitHub"]
    GH -->|CodeConnections| Source["CodePipeline: Source"]
    Source -->|artifact| Build["CodeBuild: test + package"]
    Build -->|artifact| S3[("S3 Artifact Store")]
    Build -->|logs| CW["CloudWatch Logs"]
```

## Pipeline Stages

1. **Source** - CodePipeline pulls the latest commit from GitHub through a CodeConnections connection.
2. **Build and Test** - CodeBuild installs dependencies, runs the pytest suite, and packages the application following `buildspec.yml`.

If the tests fail, the pipeline stops and the build is marked as failed.

## Project Structure

```
aws-cicd-pipeline/
├── src/
│   └── textutils.py          # Sample application code
├── tests/
│   └── test_textutils.py     # Test suite (15 tests)
├── infrastructure/
│   └── template.yaml         # CloudFormation - the entire pipeline
├── buildspec.yml             # CodeBuild instructions
└── .gitignore
```

## Deploy

### Prerequisites
- AWS CLI configured
- A GitHub repository containing this code

### 1. Deploy the pipeline
```bash
aws cloudformation deploy \
  --template-file infrastructure/template.yaml \
  --stack-name cicd-pipeline \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides GitHubOwner=nexusites GitHubRepo=aws-cicd-pipeline GitHubBranch=main \
  --region eu-west-1
```

### 2. Authorise the GitHub connection (one-time, manual)
CodeConnections creates the GitHub connection in a PENDING state for security. Open the AWS console -> Developer Tools -> Settings -> Connections, select `github-cicd-connection`, and click **Update pending connection** to complete the GitHub authorisation. The status must become **Available** before the pipeline can run.

### 3. Trigger it
Push any commit to the main branch, or open the pipeline in the console and click **Release change**.

## Test Locally
```bash
pip install pytest
python -m pytest tests/ -v
```

## Key Design Decisions

- The entire pipeline is one CloudFormation template - reproducible and version-controlled, no manual console clicking to recreate it.
- CodeConnections (not stored access tokens) handles GitHub auth, which is the current AWS-recommended approach.
- Least-privilege IAM roles - separate roles for CodePipeline and CodeBuild, each scoped to only what it needs.
- BUILD_GENERAL1_SMALL compute and an artifact lifecycle rule keep everything within the Free Tier.

## AWS Services Used

CodePipeline, CodeBuild, CodeConnections, S3, IAM, CloudWatch, CloudFormation

## Author

Riccardo Lotronto - https://github.com/nexusites
