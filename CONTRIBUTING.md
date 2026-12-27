# Add a skill

Choose a short lowercase name with single hyphens between words. From the repository root, run the following commands with your chosen name.

```sh
name=my-skill
mkdir -p "skills/$name"
cp templates/SKILL.md.template "skills/$name/SKILL.md"
cp tests/notion-suggestion.md "tests/$name.md"
```

1. Match the YAML `name` to the folder. Write a description that helps an agent recognize the request. Follow the [Agent Skills specification](https://agentskills.io/specification).
2. Replace the template guidance with concrete instructions. Keep any scripts, references and assets inside the skill folder and use relative paths.
3. Rewrite the copied test cases with sample prompts and observable results. Cover a successful request, missing access and recovery from interruption.
4. Link the skill file in the README catalog, list required tools and update the changelog. Use fictional examples and remove secrets, private URLs and personal data.
5. Run the checks below with Python 3.11+ in a virtual environment.

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s tests -v
npx skills add . --list
```

CI runs the Python checks for metadata, documentation and validator behavior. Run the manual cases in a disposable workspace with the intended connector. Include the agent, results and any skipped checks in your pull request.
