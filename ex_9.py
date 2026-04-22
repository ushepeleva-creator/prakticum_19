class StrandsDNA:
    """Manages a collection of unique DNA strands and identifies the longest ones."""
    def __init__(self):
        """Initializes an empty list to store unique DNA strands."""
        self.strands = []

    def add_strands(self, strands):
        """
        Splits a string of space-separated DNA strands and adds new unique strands.

        Args:
            strands: A string containing space-separated DNA strands.
        """
        new_strand = strands.split()
        for strand in new_strand:
            if strand not in self.strands:
                self.strands.append(strand)

    def get_max_strands(self):
        """
        Finds all unique DNA strands with maximum length and returns them as a string.

        Returns:
            A space-separated string of the longest unique strands, sorted.
        """
        max_len = max(len(strand) for strand in self.strands)
        max_strands = []
        for strand in self.strands:
            if len(strand) == max_len:
                max_strands.append(strand)
        max_strands = sorted(set(max_strands))
        return ' '.join(max_strands)

    def __str__(self):
        """Returns all stored strands as a single space-separated string."""
        return ' '.join(self.strands)


covid_19 = StrandsDNA()
covid_19.add_strands('GAAM ACCGTT TTGAC TGGGAC')
print(covid_19)
covid_19.add_strands('ACCT AGGCT TGGGAC')
covid_19.add_strands('ACATTTT TAATTC')
print(covid_19)
print(covid_19.get_max_strands())
