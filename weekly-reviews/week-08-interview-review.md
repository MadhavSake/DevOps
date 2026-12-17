# Week 8 interview review

Answer each in 30 seconds out loud. Full answers are in each class's `interview-questions.md`.

## Python basics ([Class 36](../09-python/class-36-python-basics/interview-questions.md))

1. List, tuple, set, dict: what is the difference?
2. Why Python instead of Bash for a script?
3. A log parser crashes on one bad line in a huge file. What do you do?
4. How do you make a script usable in CI?

## Python for ops ([Class 37](../09-python/class-37-python-for-ops/interview-questions.md))

5. How do you read YAML safely, and handle errors?
6. How do you call another program from Python?
7. A script works locally but fails in the pipeline. What do you check?
8. How do you avoid putting secrets in a script?

## boto3 and S3 ([Class 38](../09-python/class-38-boto3-s3/interview-questions.md))

9. How does boto3 find credentials?
10. A list call returns only 1,000 objects. Why?
11. How do you test code that calls AWS?
12. How do you run a boto3 script in CI without stored keys?

## boto3, EC2, and automation ([Class 39](../09-python/class-39-boto3-ec2-automation/interview-questions.md))

13. How would you stop all dev instances every evening?
14. A cleanup script deleted the wrong resources. What went wrong, and how do you prevent it?
15. A call is throttled. What do you do?

## Cloud migration ([Class 40](../09-python/class-40-cloud-migration/interview-questions.md))

16. What are the 6 Rs? What are the phases?
17. How do you migrate a large database with near-zero downtime?
18. How do you make a cutover safe, and what goes into a rollback plan?
19. Right after cutover the application is slow. What do you check?

## Self-score

| Score | Next step |
|-------|-----------|
| 15 to 19 answered clearly | Move on to Week 9 |
| 9 to 14 | Redo the practice tasks for the weak classes |
| Below 9 | Repeat the POCs, then retry |
