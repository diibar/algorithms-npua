"""Որոնում ենք նմուշի բոլոր հանդիպումները վերջավոր ավտոմատով։"""


def compute_transition_function(pattern):
    m = len(pattern)
    alphabet = set(pattern)
    transitions = []

    for state in range(m + 1):
        row = {}
        for char in alphabet:
            candidate = pattern[:state] + char
            next_state = min(m, state + 1)

            # Գտնում ենք նմուշի ամենաերկար նախածանցը,
            # որով ավարտվում է candidate-ը։
            while not candidate.endswith(pattern[:next_state]):
                next_state -= 1

            row[char] = next_state

        transitions.append(row)

    return transitions


def finite_automaton_matcher(text, pattern):
    m = len(pattern)
    if m == 0:
        return list(range(len(text) + 1))

    transitions = compute_transition_function(pattern)
    matches = []
    state = 0

    for index, char in enumerate(text):
        # Նմուշում չհանդիպող նիշի անցումը միշտ 0 է։
        state = transitions[state].get(char, 0)
        if state == m:
            matches.append(index - m + 1)

    return matches


if __name__ == "__main__":
    text = input("Մուտքագրիր տեքստը՝ ")
    pattern = input("Մուտքագրիր որոնվող նմուշը՝ ")
    matches = finite_automaton_matcher(text, pattern)
    print("Հանդիպումների սկզբնական ինդեքսները՝", matches)
