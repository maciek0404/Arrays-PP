###
# Prints test statistics
#
test_results = [
   False, True, False, True, True,
   True, True, False, True, True,
   False, True, True, True, False
]

# calculates the number of test questions
question_number = len(test_results)

# calculates the number of correct answers
correct_answers = 0
incorrect_answers = 0
for answer in test_results:
    if answer == True:
        correct_answers += 1
    elif answer == False:
        incorrect_answers += 1

percentok = (correct_answers / len(test_results)) * 100
   


print('TEST STATISTICS')
print('===============')
print('Number of questions:', len(test_results))
print(f'Number of correct answers: {correct_answers}')
print(f'Number of incorrect answers: {incorrect_answers}')
print(f'Percente of correct answers: {percentok}')
