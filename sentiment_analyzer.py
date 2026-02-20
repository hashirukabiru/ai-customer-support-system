# sentiment_analyzer.py
"""
Enhanced sentiment analysis with numerical scoring and confidence metrics.
"""
from typing import Dict, Any, Tuple
import re


class SentimentAnalyzer:
    """
    Analyzes sentiment and provides numerical scores.
    """
    
    # Keyword-based sentiment indicators
    POSITIVE_KEYWORDS = {
        'thank', 'thanks', 'grateful', 'appreciate', 'excellent', 'great', 
        'wonderful', 'amazing', 'perfect', 'love', 'happy', 'satisfied',
        'good', 'helpful', 'fantastic', 'pleased', 'awesome'
    }
    
    NEGATIVE_KEYWORDS = {
        'terrible', 'horrible', 'awful', 'worst', 'hate', 'angry', 'frustrated',
        'disappointed', 'useless', 'pathetic', 'disgusted', 'furious', 'unacceptable',
        'cancel', 'refund', 'complaint', 'problem', 'issue', 'broken', 'failed',
        'error', 'bug', 'crash', 'slow', 'poor', 'bad'
    }
    
    URGENCY_KEYWORDS = {
        'urgent', 'asap', 'immediately', 'emergency', 'critical', 'now',
        'help', 'urgent!', 'please help', 'right now', 'urgent!!', 'quickly',
        'hurry', 'time-sensitive', 'deadline'
    }
    
    @staticmethod
    def analyze_sentiment(text: str, ai_sentiment: str = None, 
                         ai_score: float = None) -> Dict[str, Any]:
        """
        Perform enhanced sentiment analysis.
        
        Args:
            text: Input text to analyze
            ai_sentiment: AI-provided sentiment (optional)
            ai_score: AI-provided score (optional)
            
        Returns:
            Dictionary with sentiment details
        """
        text_lower = text.lower()
        
        # Count keyword matches
        positive_count = sum(1 for word in SentimentAnalyzer.POSITIVE_KEYWORDS 
                           if word in text_lower)
        negative_count = sum(1 for word in SentimentAnalyzer.NEGATIVE_KEYWORDS 
                           if word in text_lower)
        
        # Calculate rule-based score
        rule_score = SentimentAnalyzer._calculate_rule_score(
            positive_count, negative_count, text_lower
        )
        
        # Combine with AI score if available
        if ai_score is not None:
            # Weighted average: 70% AI, 30% rules
            combined_score = (ai_score * 0.7) + (rule_score * 0.3)
            confidence = 0.85
        else:
            combined_score = rule_score
            confidence = 0.6
        
        # Determine sentiment category
        if combined_score > 0.2:
            sentiment = "positive"
        elif combined_score < -0.2:
            sentiment = "negative"
        else:
            sentiment = "neutral"
        
        # Override with AI if provided and differs significantly
        if ai_sentiment and abs(combined_score) < 0.3:
            sentiment = ai_sentiment
        
        return {
            "sentiment": sentiment,
            "sentiment_score": round(combined_score, 2),
            "sentiment_confidence": round(confidence, 2),
            "positive_indicators": positive_count,
            "negative_indicators": negative_count,
            "score_breakdown": {
                "ai_score": ai_score,
                "rule_score": round(rule_score, 2),
                "combined_score": round(combined_score, 2)
            }
        }
    
    @staticmethod
    def _calculate_rule_score(positive_count: int, negative_count: int, 
                             text: str) -> float:
        """
        Calculate sentiment score based on rules.
        
        Returns:
            Float between -1.0 and 1.0
        """
        # Base score from keyword counts
        net_sentiment = positive_count - negative_count
        
        # Normalize to -1 to 1 range
        if net_sentiment > 0:
            score = min(net_sentiment / 5.0, 1.0)
        elif net_sentiment < 0:
            score = max(net_sentiment / 5.0, -1.0)
        else:
            score = 0.0
        
        # Check for intensifiers
        if any(word in text for word in ['very', 'extremely', 'really', 'so']):
            score *= 1.2
            score = max(-1.0, min(1.0, score))
        
        # Check for negations
        if any(phrase in text for phrase in ["not good", "not happy", "not satisfied"]):
            score = min(-0.3, score)
        
        # Exclamation marks indicate intensity
        exclamation_count = text.count('!')
        if exclamation_count > 0:
            score *= (1 + exclamation_count * 0.1)
            score = max(-1.0, min(1.0, score))
        
        return score
    
    @staticmethod
    def detect_urgency(text: str) -> Dict[str, Any]:
        """
        Detect urgency indicators in the message.
        
        Args:
            text: Input text
            
        Returns:
            Dictionary with urgency information
        """
        text_lower = text.lower()
        
        # Find urgency keywords
        found_indicators = [
            keyword for keyword in SentimentAnalyzer.URGENCY_KEYWORDS
            if keyword in text_lower
        ]
        
        # Check for patterns
        has_multiple_exclamations = text.count('!') >= 2
        has_all_caps = bool(re.search(r'\b[A-Z]{4,}\b', text))
        
        urgency_score = len(found_indicators)
        if has_multiple_exclamations:
            urgency_score += 1
        if has_all_caps:
            urgency_score += 1
        
        # Determine urgency level
        if urgency_score >= 3:
            urgency_level = "critical"
        elif urgency_score >= 2:
            urgency_level = "high"
        elif urgency_score >= 1:
            urgency_level = "medium"
        else:
            urgency_level = "low"
        
        return {
            "urgency_level": urgency_level,
            "urgency_score": urgency_score,
            "urgency_indicators": found_indicators,
            "has_multiple_exclamations": has_multiple_exclamations,
            "has_all_caps": has_all_caps
        }
