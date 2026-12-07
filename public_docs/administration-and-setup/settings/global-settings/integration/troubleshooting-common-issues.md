# Troubleshooting Common Issues

| Symptom | Likely cause and what to do |
| --- | --- |
| **Configure** does not save the identity provider. | No metadata file was selected. Select the identity provider XML with **Import** first; a Tenant ID alone is not enough. |
| Configuration is accepted but sign-in fails. | You may have uploaded the DocBits service provider metadata instead of the identity provider metadata. Export the XML from your identity provider and import that file. |
| The identity provider rejects the request. | Compare the Entity ID, SSO Url (assertion consumer URL) and SLO Url at the identity provider with the values in **SSO Service Provider Settings**. Each address must be complete, including scheme, host and path. |
| Sign-in works but the user lands in the wrong organisation or has the wrong access. | Check that the user's email in the identity provider matches the DocBits user and check the user's assignment at the identity provider. |
| SSO worked before and stopped. | The certificate or metadata of the identity provider may have expired or been renewed. Export the current metadata and import it again. |
| Sign-out does not end the session at other applications. | Single Log-Out only works when both the identity provider and DocBits support and have configured it. |

If you cannot find the cause, keep your administrator session, note the time of the failed sign-in and the user, and contact DocBits support or your identity provider administrator.

See [Configuring Single Sign-On (SSO)](configuring-single-sign-on-sso/README.md) for the setup guides.
