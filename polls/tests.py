from django.test import TestCase
import datetime
from django.utils import timezone
from django.urls import reverse
from .models import Question

class questionmodeltests (TestCase):

    def test_was_published_recently_with_future_ques(self):
        time =  timezone.now()+ datetime.timedelta(days=30)
        future_ques= Question(pub_date = time)
        self.assertIs(future_ques.was_published_recently(),False)
    
    def test_was_published_recently_with_old_question(self):
        """
        was_published_recently() returns False for questions whose pub_date
        is older than 1 day.
        """
        time = timezone.now() - datetime.timedelta(days=1, seconds=1)
        old_question = Question(pub_date=time)
        self.assertIs(old_question.was_published_recently(), False)


    def test_was_published_recently_with_recent_question(self):
        """
        was_published_recently() returns True for questions whose pub_date
        is within the last day.
        """
        time = timezone.now() - datetime.timedelta(hours=23, minutes=59, seconds=59)
        recent_question = Question(pub_date=time)
        self.assertIs(recent_question.was_published_recently(), True)

def create_question(question_text,day):
    time=timezone.now()+datetime.timedelta(days=day)
    return Question.objects.create(question_text=question_text,pub_date=time)

class QuestionIndexViewTest(TestCase):
    def test_no_question(self):
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code,200)
        self.assertContains(response,'No polls are available.')
        self.assertQuerySetEqual(response.context['latest_question_list'],[])

    def test_past_question(self):
        question = create_question(question_text="past question",day=-30)
        response = self.client.get(reverse('polls:index'))   
        self.assertQuerySetEqual(response.context['latest_question_list'],[question])

    def test_future_question(self):
        question = create_question(question_text="future question",day=30)
        response = self.client.get(reverse('polls:index'))   
        self.assertQuerySetEqual(response.context['latest_question_list'],[])

    def test_past_and_future_question(self):
        question = create_question(question_text="past question",day=-30)
        create_question(question_text="future question",day=30)
        response = self.client.get(reverse('polls:index'))   
        self.assertQuerySetEqual(response.context['latest_question_list'],[question])

    def test_past_and_future_question(self):
        question1 = create_question(question_text="past question1",day=-30)
        question2=create_question(question_text="past question1",day=-31)
        response = self.client.get(reverse('polls:index'))   
        self.assertQuerySetEqual(response.context['latest_question_list'],[question1,question2])

class QuestionDetailViewTests(TestCase):
    def test_future_question(self):
        """
        The detail view of a question with a pub_date in the future
        returns a 404 not found.
        """
        future_question = create_question(question_text="Future question.", day=5)
        url = reverse("polls:detail", args=(future_question.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_past_question(self):
        """
        The detail view of a question with a pub_date in the past
        displays the question's text.
        """
        past_question = create_question(question_text="Past Question.", day=-5)
        url = reverse("polls:detail", args=(past_question.id,))
        response = self.client.get(url)
        self.assertContains(response, past_question.question_text)