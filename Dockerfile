# Package check for a prompt-only Skill submission.
# It does not need a GPU or any scientific runtime: the Skill installs by copying
# SKILL.md into the platform's skills directory, and this image proves that copy
# step plus the contract self-check run cleanly from a clean base.
FROM python:3.12-slim

WORKDIR /app/submission
COPY . /app/submission

RUN mkdir -p /skills/weekly-skill \
    && cp /app/submission/SKILL.md /skills/weekly-skill/SKILL.md

RUN python /app/submission/src/reproduce.py

CMD ["python", "/app/submission/src/reproduce.py"]
