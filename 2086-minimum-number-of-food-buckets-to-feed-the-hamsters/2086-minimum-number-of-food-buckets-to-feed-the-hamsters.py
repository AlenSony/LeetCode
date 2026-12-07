class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        room = list(hamsters)
        count = 0
        n = len(room)

        for i in range(n):
            if room[i] == 'H':

                # Check if a bucket already exists on the left
                if i > 0 and room[i-1] == 'B':
                    continue

                # Prefer placing a bucket on the right
                elif i+1 < n and room[i+1] == '.':
                    room[i+1] = 'B'
                    count += 1

                # Otherwise, place a bucket on the left
                elif i > 0 and room[i-1] == '.':
                    room[i-1] = 'B'
                    count += 1

                # No available position
                else:
                    return -1

        return count

        