"""Scheduler for background tasks."""
import logging

from apscheduler.schedulers.background import BackgroundScheduler

from app.workers.price_checker import check_prices

logger = logging.getLogger(__name__)
scheduler = BackgroundScheduler()


def start_scheduler() -> None:
    """Start background scheduler with all jobs."""
    scheduler.add_job(check_prices, "interval", hours=12, id="check_prices")
    scheduler.start()
    logger.info("Scheduler started with 1 job")
