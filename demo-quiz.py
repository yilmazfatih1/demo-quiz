# Question
class Question:
    def __init__(self,text,choices,answer):
        self.text = text
        self.choices = choices
        self.answer = answer
    def checkAnswer(self,answer):
        return self.answer == answer
    
# Quiz
class Quiz:
    def __init__(self,questions):
        self.questions = questions
        self.score = 0
        self.questionIndex = 0
    def getQuestion(self):
        return self.questions[quiz.questionIndex]
    def displayQuestion(self):
        question = self.getQuestion()
        print(f"Question {self.questionIndex + 1}: {question.text} ")

        for q in question.choices:
            print('-' + q)
        
        answer = input("Answer: ")
        self.guess(answer)
        self.loadQuestion()

    def guess(self,answer):
        question = self.getQuestion() # type:Question
        if question.checkAnswer(answer):
            self.score += 1
        self.questionIndex += 1

    def loadQuestion(self):
        if len(self.questions) == self.questionIndex:
            self.showScore()
        else:
            self.displayProgress()
            self.displayQuestion()

    def showScore(self):
        print("Score: ", self.score)
    
    def displayProgress(self):
        totalQuestion = len(self.questions)
        questionNumber = self.questionIndex

        if questionNumber > totalQuestion:
            print("Quiz is done")
        else: 
            print(f"Question {questionNumber} of {totalQuestion}".center(100,'*'))
q1 = Question("Which programming language is the best ?", ['C#','python','javascript','java'],"python")
q2 = Question("Which programming language is most popular ?", ['python','javascript','C#','java'],"python")
q3 = Question("Which programming language has the best earning ?",['C#','javascript','python','java'],"python")
questions = [q1,q2,q3]
# print(q1.checkAnswer('python'))
# print(q2.checkAnswer('c#'))

quiz = Quiz(questions)
# question = quiz.getQuestion
quiz.loadQuestion()
