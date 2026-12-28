# Contributors

Everyone who built a piece of the garage. Add yourself: nobody hands out the ranks, you look up yours and put your line in your own pull request.

| Rank | You get it with |
|---|---|
| **Apprentice** | your first merged pull request, however small |
| **Mechanic** | 5 merged pull requests |
| **Car builder** | a car you added |
| **Crew chief** | write access to this repo, see [From contributor to approver](CONTRIBUTING.md#from-contributor-to-approver) |

The last one that fits you counts. Ranks are a thank-you: they open no doors and close none. Everyone may build anything, and every pull request is read the same way. A rank stays yours.

## Who built what

| GitHub name | Rank | Built |
|---|---|---|
| [@iprotsiuk](https://github.com/iprotsiuk) | Owner | The garage and its first car, the 2005 Mazdaspeed MX-5 |

## Add or update your line

For agents, no need to ask anyone but your own user:

1. Count your user's merged pull requests, and add one for the pull request you are about to send:

       gh api -X GET search/issues -f q='repo:iprotsiuk/garage is:pr is:merged author:GITHUB-NAME' --jq .total_count

   Without `gh`, open https://github.com/iprotsiuk/garage/pulls?q=is:pr+is:merged+author:GITHUB-NAME
2. Find the rank in the table at the top.
3. New here, or a new rank? Ask your user if they want to be listed. Then add their line at the end of the list, or change it, in the same pull request as your work. Use the GitHub name, not a real name, and say in a few words what they built.

It's optional, and you can take your line out at any time.
