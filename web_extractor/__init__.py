"""Framework d'extraction Web configurable."""
from .WebScraper_Extractor import  WebScraper
from .factory import ExtractorFactory
from .orchestrator import Orchestrator
__all__ = ["WebScraper", "ExtractorFactory", "Orchestrator"]
