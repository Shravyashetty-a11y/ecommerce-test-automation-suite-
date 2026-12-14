"""
Measures browser page load performance using the Navigation Timing API
via Selenium's execute_script.
"""

from utils.logger import get_logger

logger = get_logger(__name__)


def measure_page_load(driver) -> dict:
    """
    Collects page load metrics (in milliseconds) from the current page:
    - ttfb_ms: Time to First Byte
    - dom_interactive_ms: Time until DOM is interactive
    - page_load_ms: Full page load duration
    """
    metrics = driver.execute_script(
        """
        const nav = performance.getEntriesByType('navigation')[0];
        if (nav) {
            return {
                ttfb_ms: Math.round(nav.responseStart - nav.requestStart),
                dom_interactive_ms: Math.round(nav.domInteractive - nav.startTime),
                page_load_ms: Math.round(nav.loadEventEnd - nav.startTime)
            };
        }
        const t = performance.timing;
        return {
            ttfb_ms: t.responseStart - t.requestStart,
            dom_interactive_ms: t.domInteractive - t.navigationStart,
            page_load_ms: t.loadEventEnd - t.navigationStart
        };
        """
    )
    logger.info(
        f"Performance metrics | URL={driver.current_url} | "
        f"TTFB={metrics['ttfb_ms']}ms | "
        f"DOMInteractive={metrics['dom_interactive_ms']}ms | "
        f"PageLoad={metrics['page_load_ms']}ms"
    )
    return metrics
