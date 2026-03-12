"""
Tests for the Sentiment Analysis Application
"""
import pytest


def test_app_imports():
    """Test that the application imports necessary modules"""
    try:
        import streamlit
        import textblob
        assert True
    except ImportError:
        pytest.fail("Required modules not installed")


def test_textblob_sentiment():
    """Test TextBlob sentiment analysis"""
    from textblob import TextBlob
    
    # Test positive sentiment
    positive_blob = TextBlob("I love this!")
    assert positive_blob.sentiment.polarity > 0
    
    # Test negative sentiment
    negative_blob = TextBlob("I hate this!")
    assert negative_blob.sentiment.polarity < 0
    
    # Test neutral sentiment
    neutral_blob = TextBlob("The weather is sunny.")
    assert -0.2 < neutral_blob.sentiment.polarity < 0.2


def test_sentiment_scores_range():
    """Test that sentiment scores are within expected ranges"""
    from textblob import TextBlob
    
    text = TextBlob("This is a test message")
    polarity = text.sentiment.polarity
    subjectivity = text.sentiment.subjectivity
    
    # Polarity should be between -1 and 1
    assert -1 <= polarity <= 1
    
    # Subjectivity should be between 0 and 1
    assert 0 <= subjectivity <= 1
