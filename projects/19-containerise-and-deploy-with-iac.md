# 19. Containerise and deploy with infrastructure as code

| Field | Value |
|-------|-------|
| Level | L2 (see [the ladder](../guide/03-project-ladder.md)) |
| Lane | DevOps and SRE (also backend) |
| Estimated hours | 12 |
| Prerequisites | An app with an HTTP endpoint and tests, such as [03 REST API with auth](03-rest-api-with-auth.md); basic Linux command line |

## Summary

Take an existing small service, package it as a small and safe container image, and deploy it to a cloud or a local cluster using code you can destroy and recreate on demand. You prove it by tearing everything down and bringing it back from the repository alone.

## What you'll learn

- Writing a Dockerfile with a small attack surface and fast rebuilds
- Describing infrastructure in code and reviewing a plan before applying it
- Passing configuration and secrets without baking them into images
- Health checks and readiness
- Tear-down and rebuild as a test

## Spec

**Image.**

- Multi-stage build, runs as a non-root user, no build tools in the final image.
- Image tag is the git commit, never only `latest`.
- A health endpoint is checked by the container platform.

**Infrastructure.**

- One infrastructure as code tool of your choice defines: the compute (a container service, a small VM or a local cluster), networking rules, a place for configuration and a secret, and a public URL.
- State is stored somewhere other than only your laptop, or you document why local state is acceptable here.
- Only the ports you need are open.

**Deploy.** A single documented command or a CI job on merge builds the image, pushes it to a registry and updates the deployment.

Worked example: you run the destroy command, confirm the URL no longer responds, run the apply command from a fresh clone, and the health endpoint answers 200 again. You record the time it took.

Non-goals: multi-region, autoscaling, service mesh.

## Milestones

1. **Image (3 hours):** small, non-root, reproducible build.
2. **Infrastructure code (4 hours):** plan reviewed, first apply.
3. **Pipeline (3 hours):** build, push, deploy on merge.
4. **Rebuild test and docs (2 hours):** destroy, rebuild, proof card.

## Acceptance criteria

- [ ] `docker build` from a clean clone succeeds, and the README lists the final image size.
- [ ] The container runs as a non-root user (a command in the README shows the user).
- [ ] No secret appears in the image layers or the repository history (a scan command is documented, and its result is shown).
- [ ] The infrastructure plan shows only the resources described in the README, and the README lists each with its purpose.
- [ ] The deployed health URL answers successfully, and the platform restarts the container after you kill the process (log or screenshot).
- [ ] Merging a change to the default branch deploys it with no manual steps, and the deployed image tag matches the commit.
- [ ] Destroy and rebuild from a fresh clone succeeds, and the elapsed time is in the README.
- [ ] The README states the monthly cost estimate and how to destroy everything to stop charges.

## Stretch goals

- Add a staging environment from the same code with different variables
- Scan the image for known vulnerabilities in CI and fail above a threshold you choose
- Pin base images by digest and set up automatic update pull requests

## Rubric

Score yourself with evidence (link, test name, measurement). Solid on every row is a pass.

| Criterion | Basic | Solid | Excellent |
|-----------|-------|-------|-----------|
| Correctness | Container runs and is reachable | Health checks, restart and non-root verified | Rebuild from scratch tested repeatedly with the same result |
| Quality and tests | Manual deploy | Pipeline deploys on merge | Plan output reviewed in pull requests, image scan gate |
| Operability and docs | Works on your account | Stranger can deploy to their own account | Cost, teardown and config documented with troubleshooting |
| Judgment and honesty | Says it is production ready | Lists what is missing for production | Explains each open port and each IAM or permission grant |

## Proof to publish

- Image size before and after your multi-stage build
- The destroy and rebuild timing
- The infrastructure resource list with a reason for each
- One mistake that the plan output caught before it was applied

## Starter links

- Container build best practices from your container tool's documentation
- The documentation of your infrastructure as code tool
- Your cloud provider's pricing calculator (record the date you used it)
