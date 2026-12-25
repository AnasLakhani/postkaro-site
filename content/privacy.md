---
title: PostKaro Privacy Policy
---

# Privacy Policy

*Last updated: 25 December 2026*

Anas Lakhani maintains this PostKaro distribution and informational website. PostKaro runs a
local web interface on your computer, with no PostKaro cloud account or central post storage.

## Information the app uses

PostKaro keeps information needed for account connections and your posting instructions:

- Account identifiers, names, selected destinations such as Pages, boards or subreddits, and
  connection status. Provider sessions may include profile metadata, such as Bluesky email and
  verification information.
- App credentials, access tokens, refresh tokens and their expiry dates. These authorize requests
  to the platforms you connect.
- Selected video file paths, thumbnails, captions, titles, links, posting times, upload identifiers,
  results, errors and local activity history.

This information supports drafts, uploads, publishing, connection renewal and status checks.
The app does not fetch private messages, followers or social analytics. A local authentication
cookie protects access to the app; it is not an advertising or tracking cookie.

## What is sent to connected services

Login information goes to the service you connect. Selected content and metadata go to the
destination you choose. Services also receive normal connection information such as your IP address.

- **TikTok:** PostKaro requests `user.info.basic` and `video.upload`, reads your account identifier
  and display name, and uploads selected videos to your TikTok Inbox. You finish editing and
  publishing in TikTok. Saved captions and titles are not transferred by this upload flow.
- **YouTube, Facebook, Instagram, Bluesky, Pinterest, LinkedIn and X:** PostKaro sends supported
  media and post metadata through their APIs and checks upload or publication status.
- **Threads:** PostKaro sends your caption and the public video URL you supply. Meta retrieves
  the video from that host; the host's privacy practices also apply.
- **Reddit:** PostKaro submits a title and text or link to your chosen subreddit. It does not upload
  the local video file.
- **Quora:** There is no account connection or automatic publishing. You copy the draft, publish
  it yourself and optionally save the published link in PostKaro.

The app does not send your local queue or platform tokens to this website or to Anas Lakhani.
Connected services handle received information under their own terms and privacy policies.
For Google services, see the [Google Privacy Policy](https://policies.google.com/privacy) and
[Google API Services User Data Policy](https://developers.google.com/terms/api-services-user-data-policy),
including its Limited Use requirements. PostKaro uses Google data for the requested account and
posting functions, not for advertising or training AI models.

## Storage, retention and removal

Platform credentials are encrypted locally, with the key normally in the operating system's
password store. Without a supported password store, a local key file is used; someone able to read
both files could access the credentials.

PostKaro does not encrypt the local SQLite database, settings, media or logs. These remain until
removed; history is not automatically deleted. Protect your device and backups.

Disconnecting deletes the local account entry and its tokens; saved developer-app settings,
drafts and history remain. Where implemented, the app attempts remote revocation; this can fail.
Pinterest and LinkedIn disconnection removes local credentials only. Revoke permissions directly
in the platform's account settings when needed. Disconnecting does not delete uploaded or published
platform content.

To remove stored accounts, drafts and history, stop PostKaro and delete its data/configuration folders:
`~/Library/Application Support/postkaro` on macOS, `%LOCALAPPDATA%\postkaro` on Windows, or the
`postkaro` folders under your XDG data/configuration directories on Linux. Service logs, original
media and backups elsewhere must be removed separately. Manage platform-held content through that platform.

## Website and support

We add no advertising, analytics or tracking tools to the app or this website. GitHub Pages hosts
the website and may collect technical visit data, including IP addresses and request information,
under [GitHub's Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).

If you voluntarily submit a support issue, Anas Lakhani and GitHub receive what you submit; public
issues can be read by others. Use the [contact page](https://github.com/AnasLakhani/postkaro-site/issues) for questions or to request a
private contact method. Do not post tokens, app secrets, private media or sensitive personal data
in a public issue. Updated policies will appear here with a revised date.
