# PathGuard: The Local Directory Integrity Monitor

PathGuard is a lightweight CLI tool designed to help developers and power users track unauthorized changes in sensitive local directories. Upon initialization, the tool generates a hidden SHA-256 hash manifest of all files within a specified path. When run subsequently, it compares the current file state against the stored manifest, reporting any added, deleted, or modified files. This is perfect for monitoring configuration folders or small project directories where you want to ensure no unexpected modifications have occurred without the overhead of a full Git repository.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd pathguard:-the-local-directory-integrity-monitor
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start PathGuard: The Local Directory Integrity Monitor.

## Project Structure

```
├── cli.py
├── scanner.py
├── hasher.py
├── storage.py
├── reporter.py
├── requirements.txt
└── README.md
```

## Modules

- **entry_point**: Core module for entry_point functionality.
- **core**: Core module for core functionality.
- **utils**: Core module for utils functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
