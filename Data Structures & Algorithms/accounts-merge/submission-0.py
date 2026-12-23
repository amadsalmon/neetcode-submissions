class UserNode:
    name: str
    emails: Set[str]

    def __init__(self, name: str, emails: Set[str] = []):
        self.name = name
        self.emails = emails
    
    def get_emails(self) -> List[str]:
        return list(self.emails)
    
    def get_as_account(self) -> List[str]:
        result = []
        result.append(self.name)
        result += sorted(self.emails)
        return result

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        emails_to_users: dict[str, List[UserNode]] = {}

        """
        {
            "neet1@gmail.com": UserNode(Neet1)
            "neet2@gmail.com": UserNode(Neet2)
            "neet1-bis@gmail.com": UserNode(Neet1)
        }
        """

        for account in accounts:
            account_name = account[0]
            account_emails = set(account[1:])

            # Initial pass to understand if we already have the user at all in the database
            known_user = False
            for email in account_emails:
                if email in emails_to_users:
                    known_user = True

            if not known_user:
                new_user = UserNode(account_name, account_emails)
                for email in account_emails:
                    emails_to_users[email] = new_user
            else:
                # If we know the user we'll need to collect all existing nodes and consolidate into one User node.
                known_emails = set(account_emails)
                for email in account_emails:
                    if email in emails_to_users:
                        known_emails.update(emails_to_users[email].get_emails())
                        del emails_to_users[email]
                new_user = UserNode(account_name, known_emails)
                for email in known_emails:
                    emails_to_users[email] = new_user

        all_users = set()

        for email, user in emails_to_users.items():
            all_users.add(user)

        return [user.get_as_account() for user in all_users]







