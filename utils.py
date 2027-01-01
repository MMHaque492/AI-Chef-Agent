import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Example usage
logging.info('Starting AI-Chef-Agent', extra={'recipe_name': 'Spaghetti Carbonara', 'cuisine': 'Italian'}