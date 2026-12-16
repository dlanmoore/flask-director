# Flask Director

A URL shortening application built with Flask, featuring custom link aliases, a way to visit links using a GUI, a way to visit links directly from the URL and persistent link storage in a SQLite3 database. The website is self-hosted on a Steam Deck using Gunicorn as the WSGI HTTP server and uses Cloudflare Tunnels to securely route external traffic to the application.

## Features

- **Custom Alias Creation:** Users can choose a destination URL and a unique alias to build their own shortened link.
- **A GUI for visiting links:** Users can visit links by using a GUI webpage if more comfortable.
- **URL Redirection:** Users can also visit links directly through the URL to be redirected instantly without the use of a GUI.
- **Persistent Link Storage:** Links are stored in an SQLite3 database and remain available between sessions.
- **Input Validation:** Destination URLs and link aliases are validated to prevent invalid input.
- **Cross-site Request Forgery Protection:** Flask-WTF provides protection against CSRF.

## TODO

- **COMPLETED:** Add a 404 page.
- Add rate limiting.
- **COMPLETED:** Implement a Containerfile for Docker compatibility.
- Add link expiry.

## Known Issues

- No known issues as of 2026-12-15.

Hosted at [director.dylanmoore.uk](https://director.dylanmoore.uk)
