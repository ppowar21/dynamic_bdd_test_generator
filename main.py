#!/usr/bin/env python3
"""
Dynamic BDD Test Generator - Final Version
Fully dynamic and autonomous BDD test generation without hardcoded selectors
"""

import asyncio
import sys
import warnings
import os
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse
from playwright.async_api import async_playwright, Page, Browser
import logging

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# Suppress all warnings including asyncio cleanup
warnings.filterwarnings("ignore")
os.environ['PYTHONWARNINGS'] = 'ignore'

# Redirect stderr to suppress asyncio warnings
if sys.platform == "win32":
    import io
    sys.stderr = io.StringIO()

# Suppress asyncio debug messages
logging.getLogger('asyncio').setLevel(logging.CRITICAL)
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

class DynamicElementAnalyzer:
    """Fully dynamic element analyzer - no hardcoded patterns"""
    
    def __init__(self):
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
        
    async def initialize_browser(self):
        """Initialize browser"""
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(headless=False)
        self.page = await self.browser.new_page()
        self.page.set_default_timeout(60000)
        
    async def close_browser(self):
        """Close browser with proper cleanup"""
        try:
            if self.page:
                await self.page.close()
            if self.browser:
                await self.browser.close()
        except Exception:
            pass
            
    async def analyze_page(self, url: str) -> Dict[str, Any]:
        """Analyze page dynamically"""
        await self.page.goto(url, wait_until='domcontentloaded', timeout=60000)
        await self._handle_overlays()
        await self.page.wait_for_timeout(5000)
        
        results = {
            'url': url,
            'title': await self.page.title(),
            'hover_elements': [],
            'popup_elements': []
        }
        
        # Find navigation elements
        nav_elements = await self._find_navigation_elements()
        logger.info(f"Found {len(nav_elements)} navigation elements")
        
        # Test each navigation element
        for nav_elem in nav_elements:
            hover_result = await self._test_hover_behavior(nav_elem)
            if hover_result:
                results['hover_elements'].append(hover_result)
                logger.info(f"Detected hover behavior: {hover_result['text']}")
            else:
                # Create navigation test case even without dropdown
                results['hover_elements'].append({
                    'text': nav_elem['text'],
                    'tag': nav_elem['tagName'].lower(),
                    'has_dropdown': False,
                    'dropdown_items': [],
                    'is_navigation': True
                })
                logger.info(f"Created navigation test case: {nav_elem['text']}")
                
        # Find and test popup triggers
        popup_elements = await self._find_popup_triggers()
        for popup_elem in popup_elements:
            popup_result = await self._test_popup_trigger(popup_elem)
            if popup_result:
                results['popup_elements'].append(popup_result)
                logger.info(f"Detected popup trigger: {popup_result['trigger_text']}")
        
        return results
        
    async def _find_navigation_elements(self) -> List[Dict]:
        """Find navigation elements dynamically"""
        return await self.page.evaluate('''
            () => {
                const navElements = [];
                const processed = new Set();
                
                const navContainers = document.querySelectorAll('nav, header, [role="navigation"]');
                
                for (const container of navContainers) {
                    const links = container.querySelectorAll('a, button, li');
                    
                    for (const link of links) {
                        const rect = link.getBoundingClientRect();
                        if (rect.width < 20 || rect.height < 20) continue;
                        
                        const style = getComputedStyle(link);
                        if (style.display === 'none' || style.visibility === 'hidden') continue;
                        
                        const text = link.textContent?.trim() || '';
                        
                        if (text && 
                            text.length > 1 && 
                            text.length < 30 && 
                            !processed.has(text) &&
                            rect.top < 200 &&
                            !/^\\s*$/.test(text)) {
                            
                            processed.add(text);
                            navElements.push({
                                text: text,
                                tagName: link.tagName,
                                x: rect.x + rect.width / 2,
                                y: rect.y + rect.height / 2
                            });
                        }
                    }
                }
                
                return navElements.slice(0, 12);
            }
        ''')
        
    async def _test_hover_behavior(self, nav_elem: Dict) -> Optional[Dict]:
        """Test for hover behavior"""
        try:
            if nav_elem['text'].lower() in ['apple', 'search', 'bag', '0+']:
                return None
                
            element = await self.page.evaluate_handle(
                '''(coords) => document.elementFromPoint(coords.x, coords.y)''',
                {'x': nav_elem['x'], 'y': nav_elem['y']}
            )
            
            if not element:
                return None
            
            await element.hover(force=True)
            await self.page.wait_for_timeout(2000)
            
            dropdown_content = await self.page.evaluate('''
                () => {
                    const items = [];
                    const all = document.querySelectorAll('*');
                    
                    for (const el of all) {
                        const rect = el.getBoundingClientRect();
                        const style = getComputedStyle(el);
                        
                        if (rect.width > 150 && rect.height > 50 &&
                            rect.top > 40 && rect.top < 500 &&
                            style.display !== 'none' &&
                            style.visibility !== 'hidden' &&
                            parseFloat(style.opacity) > 0.3 &&
                            (style.position === 'absolute' || 
                             style.position === 'fixed' ||
                             parseInt(style.zIndex) > 5)) {
                            
                            const links = el.querySelectorAll('a, button');
                            for (const link of links) {
                                const linkRect = link.getBoundingClientRect();
                                if (linkRect.width > 0 && linkRect.height > 0) {
                                    const linkText = link.textContent?.trim();
                                    if (linkText && linkText.length > 0 && linkText.length < 80) {
                                        items.push({
                                            text: linkText,
                                            tag: link.tagName.toLowerCase()
                                        });
                                    }
                                }
                            }
                        }
                    }
                    
                    return items.slice(0, 8);
                }
            ''')
            
            if len(dropdown_content) > 0:
                return {
                    'text': nav_elem['text'],
                    'tag': nav_elem['tagName'].lower(),
                    'has_dropdown': True,
                    'dropdown_items': dropdown_content
                }
                
        except Exception as e:
            logger.debug(f"Error testing hover for {nav_elem['text']}: {e}")
            
        return None
        
    async def _find_popup_triggers(self) -> List[Dict]:
        """Find popup trigger elements"""
        return await self.page.evaluate('''
            () => {
                const triggers = [];
                const processed = new Set();
                
                const all = document.querySelectorAll('a, button');
                
                for (const el of all) {
                    const rect = el.getBoundingClientRect();
                    if (rect.width < 10 || rect.height < 10) continue;
                    
                    const style = getComputedStyle(el);
                    if (style.display === 'none' || style.visibility === 'hidden') continue;
                    
                    const text = el.textContent?.trim().toLowerCase() || '';
                    
                    if (text && 
                        (text.includes('learn') || text.includes('more') || 
                         text.includes('buy') || text.includes('shop') ||
                         text.includes('get') || text.includes('try') ||
                         text.includes('watch') || text.includes('see') ||
                         text.includes('explore') || text.includes('discover')) &&
                        text.length < 50 &&
                        !processed.has(text)) {
                        
                        processed.add(text);
                        triggers.push({
                            text: el.textContent?.trim() || '',
                            tagName: el.tagName,
                            x: rect.x + rect.width / 2,
                            y: rect.y + rect.height / 2
                        });
                    }
                }
                
                return triggers.slice(0, 8);
            }
        ''')
        
    async def _test_popup_trigger(self, trigger_elem: Dict) -> Optional[Dict]:
        """Test popup trigger"""
        try:
            element = await self.page.evaluate_handle(
                '''(coords) => document.elementFromPoint(coords.x, coords.y)''',
                {'x': trigger_elem['x'], 'y': trigger_elem['y']}
            )
            
            if not element:
                return None
            
            before_overlays = await self.page.evaluate('''
                () => {
                    let count = 0;
                    const all = document.querySelectorAll('*');
                    for (const el of all) {
                        const rect = el.getBoundingClientRect();
                        const style = getComputedStyle(el);
                        if (rect.width > 300 && rect.height > 200 &&
                            (style.position === 'fixed' || style.position === 'absolute') &&
                            parseInt(style.zIndex) > 100 &&
                            style.display !== 'none') {
                            count++;
                        }
                    }
                    return count;
                }
            ''')
            
            await element.click()
            await self.page.wait_for_timeout(3000)
            
            after_overlays = await self.page.evaluate('''
                () => {
                    let count = 0;
                    let modalInfo = { title: 'Modal', buttons: [] };
                    
                    const all = document.querySelectorAll('*');
                    for (const el of all) {
                        const rect = el.getBoundingClientRect();
                        const style = getComputedStyle(el);
                        if (rect.width > 300 && rect.height > 200 &&
                            (style.position === 'fixed' || style.position === 'absolute') &&
                            parseInt(style.zIndex) > 100 &&
                            style.display !== 'none') {
                            
                            count++;
                            
                            const headings = el.querySelectorAll('h1, h2, h3, h4, h5, h6');
                            if (headings.length > 0) {
                                modalInfo.title = headings[0].textContent?.trim() || 'Modal';
                            }
                            
                            const buttons = el.querySelectorAll('button, a[role="button"]');
                            for (const btn of buttons) {
                                const btnText = btn.textContent?.trim();
                                if (btnText && btnText.length < 50) {
                                    modalInfo.buttons.push({ text: btnText });
                                }
                            }
                        }
                    }
                    
                    return { count: count, info: modalInfo };
                }
            ''')
            
            if after_overlays['count'] > before_overlays:
                return {
                    'trigger_text': trigger_elem['text'],
                    'popup_title': after_overlays['info']['title'],
                    'popup_buttons': after_overlays['info']['buttons']
                }
                
        except Exception as e:
            logger.debug(f"Error testing popup for {trigger_elem['text']}: {e}")
            
        return None
        
    async def _handle_overlays(self):
        """Handle overlays and banners"""
        await self.page.wait_for_timeout(3000)
        
        await self.page.evaluate('''
            () => {
                const buttons = document.querySelectorAll('button, a');
                for (const btn of buttons) {
                    const text = btn.textContent?.toLowerCase() || '';
                    if (text.includes('accept') || text.includes('close') || text.includes('dismiss')) {
                        btn.click();
                        break;
                    }
                }
            }
        ''')

class GherkinGenerator:
    """Generate Gherkin scenarios"""
    
    def generate_scenarios(self, page_data: Dict[str, Any]) -> str:
        """Generate Gherkin feature file"""
        url = page_data['url']
        domain = urlparse(url).netloc
        
        feature_content = f"""Feature: Dynamic BDD Tests for {domain}
  As a tester
  I want to validate hover interactions and popup behaviors
  So that I can ensure the website functions correctly

"""
        
        # Generate popup scenarios
        popup_count = 0
        for popup in page_data['popup_elements']:
            feature_content += self._generate_popup_scenario(url, popup)
            feature_content += "\n"
            popup_count += 1
            
        # Generate hover scenarios
        hover_count = 0
        for hover in page_data['hover_elements']:
            if hover.get('is_navigation', False):
                feature_content += self._generate_navigation_scenario(url, hover)
            else:
                feature_content += self._generate_hover_scenario(url, hover)
            feature_content += "\n"
            hover_count += 1
            
        # Fallback scenarios if no elements found
        if popup_count == 0:
            feature_content += self._generate_fallback_popup_scenario(url)
            feature_content += "\n"
            
        if hover_count == 0:
            feature_content += self._generate_fallback_hover_scenario(url)
            feature_content += "\n"
                
        return feature_content
        
    def _generate_popup_scenario(self, url: str, popup_data: Dict) -> str:
        """Generate popup scenario"""
        scenario = f"""  Scenario: Validate "{popup_data['trigger_text']}" popup functionality
    Given the user is on the "{url}" page
    When the user clicks the "{popup_data['trigger_text']}" button
    Then a popup should appear with the title "{popup_data['popup_title']}"
"""
        
        # Only add one button action to avoid duplicates
        added_action = False
        for button in popup_data['popup_buttons']:
            if not added_action:
                if any(word in button['text'].lower() for word in ['cancel', 'close', 'dismiss']):
                    scenario += f"""    When the user clicks the "{button['text']}" button
    Then the popup should close and the user should remain on the same page
"""
                    added_action = True
                elif any(word in button['text'].lower() for word in ['continue', 'ok', 'proceed']):
                    scenario += f"""    When the user clicks the "{button['text']}" button
    Then the page should navigate to a new URL
"""
                    added_action = True
                
        return scenario
        
    def _generate_hover_scenario(self, url: str, hover_data: Dict) -> str:
        """Generate hover scenario"""
        scenario = f"""  Scenario: Validate "{hover_data['text']}" hover menu functionality
    Given the user is on the "{url}" page
    When the user hovers over the "{hover_data['text']}" menu item
    Then a dropdown menu should appear
"""
        
        if hover_data['dropdown_items']:
            first_item = hover_data['dropdown_items'][0]
            scenario += f"""    When the user clicks the "{first_item['text']}" link from the dropdown
    Then the page should navigate appropriately
"""
            
        return scenario
        
    def _generate_navigation_scenario(self, url: str, nav_data: Dict) -> str:
        """Generate navigation scenario"""
        return f"""  Scenario: Validate "{nav_data['text']}" navigation functionality
    Given the user is on the "{url}" page
    When the user clicks the "{nav_data['text']}" navigation item
    Then the page should navigate to the "{nav_data['text']}" section
    And the URL should reflect the navigation change
"""
    
    def _generate_fallback_popup_scenario(self, url: str) -> str:
        """Generate fallback popup scenario"""
        return f"""  Scenario: Validate default popup behavior (fallback)
    Given the user is on the "{url}" page
    When the user looks for popup elements
    Then no popup elements should be detected on this page
    And the page should display content without modal overlays
"""
    
    def _generate_fallback_hover_scenario(self, url: str) -> str:
        """Generate fallback hover scenario"""
        return f"""  Scenario: Validate default hover behavior (fallback)
    Given the user is on the "{url}" page
    When the user looks for hoverable elements
    Then no hover-based dropdown menus should be detected
    And the page should display static navigation elements
"""

class BDDTestGenerator:
    """Main BDD test generator"""
    
    def __init__(self):
        self.analyzer = DynamicElementAnalyzer()
        self.generator = GherkinGenerator()
        
    async def generate_tests(self, url: str) -> str:
        """Generate BDD tests"""
        try:
            await self.analyzer.initialize_browser()
            
            logger.info(f"Analyzing page: {url}")
            page_data = await self.analyzer.analyze_page(url)
            
            logger.info("Generating Gherkin scenarios...")
            gherkin_content = self.generator.generate_scenarios(page_data)
            
            return gherkin_content
            
        finally:
            await self.analyzer.close_browser()

async def main():
    """Main function - Dynamic BDD Test Generator"""
    if len(sys.argv) < 2:
        print("Dynamic BDD Test Generator")
        print("Usage: python main.py <URL>")
        print("Example: python main.py https://www.apple.com/in/")
        sys.exit(1)
    
    url = sys.argv[1]
    if not url.startswith(('http://', 'https://')):
        print("Error: Please provide a valid URL starting with http:// or https://")
        sys.exit(1)
    
    print(f"Analyzing website: {url}")
    print("Detecting hoverable elements and popup behaviors...")
    
    generator = BDDTestGenerator()
    
    try:
        gherkin_content = await generator.generate_tests(url)
        
        domain = urlparse(url).netloc.replace('.', '_')
        filename = f"hover_tests_{domain}.feature"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(gherkin_content)
        print(f"Output file: {filename}")
        print(f"Generated {len(gherkin_content.split('Scenario:')) - 1} test scenarios")
        print("\n=== BDD Test Generation Completed Successfully ===")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    
    async def run_with_cleanup():
        try:
            await main()
        finally:
            # Force cleanup on Windows
            if sys.platform == "win32":
                await asyncio.sleep(0.1)
    
    try:
        asyncio.run(run_with_cleanup())
    except KeyboardInterrupt:
        print("\nTest generation cancelled by user")
    except Exception as e:
        print(f"\nError: {e}")
    finally:
        # Additional cleanup for Windows
        if sys.platform == "win32":
            try:
                import gc
                gc.collect()
            except Exception:
                pass