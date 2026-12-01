class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        resSet = set()

        for addy in emails:
            local, domain = addy.split("@", 1)
            local = local.split("+", 1)[0]
            local = local.replace(".", "")
            resSet.add(local + "@" + domain)

        return len(resSet)