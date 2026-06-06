---
title: "Config"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Config

> [!abstract] In a nutshell
> Config is the set of settings that tells a program how to behave, kept separate from the code so you can change behavior without rewriting the program.

## What it is
"Config" (short for configuration) is all the adjustable knobs an application reads when it runs: which database to connect to, where to write logs, which features are turned on, what port to listen on. Instead of baking these values into the source code, you keep them in a separate place — a config file, environment variables, or a settings service.

Config files come in many formats. You will often see `.json`, `.yaml`, `.ini`, `.toml`, or `.env` files. The program reads them at startup and adjusts its behavior accordingly. The same code can then run differently in development, staging, and production just by swapping the config.

Think of a new appliance with a settings menu. The microwave's electronics never change, but you set the clock, the power level, and the language. Config is the settings menu for software: the program is fixed, but its behavior bends to whatever the config says.

> [!tip] Why it matters
> - Lets the same codebase run in many environments by changing values, not code.
> - Keeps sensitive or environment-specific values (like database URLs) out of source code.
> - Makes behavior easy to tweak without a rebuild or redeploy, when config is loaded at runtime.

## Example
```yaml
# config.yaml
database:
  host: localhost
  port: 5432
logging:
  level: debug
feature_flags:
  new_checkout: true
```
The app reads this file at startup. Flip `new_checkout` to `false` and restart, and the program behaves differently — no code change required.

## Diagram
```mermaid
flowchart LR
    A[Config file or env vars] --> B[App reads at startup]
    B --> C[App adjusts behavior]
    C --> D[Same code, different environments]
```

> [!warning] Common pitfalls
> - Hardcoding values that should be config, forcing a code change for every environment.
> - Committing secrets (passwords, API keys) into config files in version control — keep those in [[Secrets]] management instead.
> - Letting config drift between environments, so code that works in dev mysteriously fails in production.

## Review
What is config?::Settings that control how a program behaves, kept separate from the code. #flashcard
Why separate config from code?::So the same code can run in different environments by changing values, not the program. #flashcard
Name two common config file formats.::YAML and JSON (also INI, TOML, .env). #flashcard

## Related concepts
- Environment Variables — a common place to store config values.
- [[Secrets]] — sensitive config that needs extra protection.
- [[Twelve-factor]] — a methodology that says config should live in the environment.
- YAML — a popular human-friendly config format.

> [!info]- Learn more
> - [Configuration file - Wikipedia](https://en.wikipedia.org/wiki/Configuration_file)
> - [What is a config file? | Opensource.com](https://opensource.com/article/21/6/what-config-files)
> - [What is a configuration file? | TechTarget](https://www.techtarget.com/searchitoperations/definition/configuration-file)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
