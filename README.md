# NetBlood server list

The **Publish server list** workflow uses NetBlood's GameSpy discovery client to
query the default master servers and get status from Blood and Duke Nukem 3D
servers. It publishes `server-list.json` to the `server-list` branch and creates
a commit when the file changes. A refresh can publish an empty list when no
servers respond. [Pinned GameSpy client](https://github.com/CommonLoon102/NetBlood/blob/184478fc0d5e9ea525ee53b87574999a04970e70/website/browser/gamespy.py)

## Set up publishing

1. Add `NBLOOD_GAMENAME`, `NBLOOD_CIPHER`, `REDNUKEM_GAMENAME`, and
   `REDNUKEM_CIPHER` as Actions secrets in the repository running the workflow.
   [NetBlood GameSpy registration settings](https://github.com/CommonLoon102/NetBlood/blob/184478fc0d5e9ea525ee53b87574999a04970e70/docs/server-browser.md#defaults-for-github-packages)
2. Land the workflow on the repository's default branch. Run **Publish server
   list** from the Actions tab to publish the first list immediately. A successful
   run creates the `server-list` branch if needed.
3. In `CommonLoon102/NetBlood`, set the Actions variable `BROWSER_SERVER_LIST_URL`
   to `https://raw.githubusercontent.com/CommonLoon102/netblood-serverlist/server-list/server-list.json`.
   Use the publishing repository's owner in the URL if you run the workflow on
   a fork. Run NetBlood's **Publish website** workflow to embed the URL in Pages.

The workflow is scheduled every five minutes and refreshes the list once per
run. GitHub can delay scheduled jobs, and the raw GitHub URL
can cache responses for up to five minutes. [GitHub schedule documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

The JSON uses NetBlood's public directory format and lists discovered endpoints
as direct connections. A browser can join a listed server if the host supports
NetBlood's WebTransport or WebRTC transport. GameSpy status does not report
whether those transports are enabled. [NetBlood public server list format](https://github.com/CommonLoon102/NetBlood/blob/184478fc0d5e9ea525ee53b87574999a04970e70/website/browser/server/README.md#publish-the-public-server-list)
