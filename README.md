Brief:
------
File Access Utility is a Frappe/ERPNext extension that enables controlled visibility of document attachments without modifying Frappe core behavior.

By default, Frappe grants access to all attachments if a user has read permission on a document. This utility addresses that limitation by filtering attachment visibility at the UI layer, using supported client scripts and backend APIs, while keeping storage and core permission logic untouched.

The solution is upgrade-safe, configurable via a dedicated DocType, and scoped only to selected doctypes. It is designed to fail open to avoid system disruption and supports role-based, owner-based, and system-manager overrides.

Todo:
-----
File Access Utility currently relies on client-side (JavaScript) attachment filtering.

Implement server-side access validation for file downloads to create a more secure file access environment.

Explore approaches such as controlled download APIs, permission hooks, or middleware-style checks while keeping the solution core-safe and upgrade-friendly.

### File Access

To define file access policies and rights to restrict role based files

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch develop
bench install-app file_access
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/file_access
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### License

mit
