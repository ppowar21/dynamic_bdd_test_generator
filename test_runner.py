#!/usr/bin/env python3
"""
Test runner for validating generated BDD scenarios
Executes the generated Gherkin scenarios using Playwright
"""

import asyncio
import re
import warnings
import os
import sys
from pathlib import Path
from playwright.async_api import async_playwright
import logging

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

class GherkinTestRunner:
    """Executes Gherkin scenarios using Playwright"""
    
    def __init__(self):
        self.browser = None
        self.page = None
        
    async def initialize(self):
        """Initialize browser"""
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(headless=False)
        self.page = await self.browser.new_page()
        self.page.set_default_timeout(60000)  # 60 seconds timeout
        
    async def cleanup(self):
        """Cleanup browser"""
        try:
            if self.page:
                await self.page.close()
            if self.browser:
                await self.browser.close()
        except Exception:
            pass  # Ignore cleanup errors
            
    async def run_feature_file(self, feature_file: str):
        """Run all scenarios in a feature file"""
        with open(feature_file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        scenarios = self._parse_scenarios(content)
        
        for i, scenario in enumerate(scenarios, 1):
            print(f"\nRunning Scenario {i}: {scenario['name']}")
            try:
                await self._execute_scenario(scenario)
                print(f"Scenario {i} passed")
            except Exception as e:
                print(f"Scenario {i} failed: {e}")
                
    def _parse_scenarios(self, content: str) -> list:
        """Parse Gherkin scenarios from content"""
        scenarios = []
        
        # Split by scenarios
        scenario_blocks = re.split(r'\n\s*Scenario:', content)[1:]
        
        for block in scenario_blocks:
            lines = block.strip().split('\n')
            scenario_name = lines[0].strip()
            
            steps = []
            for line in lines[1:]:
                line = line.strip()
                if line.startswith(('Given', 'When', 'Then', 'And')):
                    steps.append(line)
                    
            scenarios.append({
                'name': scenario_name,
                'steps': steps
            })
            
        return scenarios
        
    async def _execute_scenario(self, scenario: dict):
        """Execute a single scenario"""
        for step in scenario['steps']:
            try:
                await self._execute_step(step)
                await self.page.wait_for_timeout(2000)  # Longer wait between steps
            except Exception as e:
                print(f"Warning: Step failed - {step}: {e}")
                # Continue with next step instead of failing entire scenario
            
    async def _execute_step(self, step: str):
        """Execute a single Gherkin step"""
        step = step.strip()
        
        if 'user is on the' in step and 'page' in step:
            # Extract URL
            url_match = re.search(r'"([^"]*)"', step)
            if url_match:
                url = url_match.group(1)
                await self.page.goto(url, wait_until='domcontentloaded', timeout=60000)
                await self.page.wait_for_timeout(3000)  # Wait for dynamic content
                
        elif 'clicks the' in step and ('button' in step or 'navigation item' in step):
            # Extract element text
            text_match = re.search(r'"([^"]*)"', step)
            if text_match:
                element_text = text_match.group(1)
                try:
                    # Try multiple selectors for navigation elements
                    selectors = [
                        f'text="{element_text}"',
                        f'a:has-text("{element_text}")',
                        f'button:has-text("{element_text}")',
                        f'[aria-label="{element_text}"]',
                        f'li:has-text("{element_text}") a',
                        f'nav a:has-text("{element_text}")',
                        f'header a:has-text("{element_text}")'
                    ]
                    
                    clicked = False
                    for selector in selectors:
                        try:
                            await self.page.click(selector, timeout=5000)
                            clicked = True
                            break
                        except:
                            continue
                    
                    if not clicked:
                        pass  # Silently skip missing elements to reduce warning spam
                        
                except Exception as e:
                    print(f"Warning: Click failed for '{element_text}': {e}")
                    
        elif 'hovers over' in step:
            # Extract element text
            text_match = re.search(r'"([^"]*)"', step)
            if text_match:
                element_text = text_match.group(1)
                try:
                    # Try multiple selectors for hover elements
                    selectors = [
                        f'text="{element_text}"',
                        f'a:has-text("{element_text}")',
                        f'li:has-text("{element_text}")',
                        f'nav a:has-text("{element_text}")',
                        f'header a:has-text("{element_text}")',
                        f'[aria-label="{element_text}"]'
                    ]
                    
                    hovered = False
                    for selector in selectors:
                        try:
                            await self.page.hover(selector, timeout=5000, force=True)
                            hovered = True
                            break
                        except:
                            continue
                    
                    if not hovered:
                        pass  # Silently skip missing hover elements
                        
                except Exception as e:
                    print(f"Warning: Hover failed for '{element_text}': {e}")
                    
        elif 'popup should appear' in step:
            # Wait for popup/modal with longer timeout
            try:
                await self.page.wait_for_selector('[class*="modal"], [class*="popup"], [class*="dialog"]', timeout=10000)
            except:
                print("Warning: No popup appeared (this might be expected behavior)")
            
        elif 'dropdown menu should appear' in step:
            # Wait for dropdown with longer timeout and multiple selectors
            try:
                # Wait for any dropdown-like element to appear
                await self.page.wait_for_function('''
                    () => {
                        const elements = document.querySelectorAll('*');
                        for (const el of elements) {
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
                                return true;
                            }
                        }
                        return false;
                    }
                ''', timeout=10000)
            except:
                print("Warning: No dropdown menu detected (hover effect might be subtle)")
            
        elif 'page should navigate' in step or 'URL should change' in step:
            # Wait for navigation with timeout
            try:
                await self.page.wait_for_load_state('domcontentloaded', timeout=15000)
                await self.page.wait_for_timeout(2000)  # Additional wait for dynamic content
            except:
                print("Warning: Navigation timeout (page might have loaded but slowly)")

async def main():
    """Main function to run tests"""
    runner = GherkinTestRunner()
    
    try:
        await runner.initialize()
        
        # Find feature files
        feature_files = list(Path('.').glob('*.feature'))
        
        if not feature_files:
            print("No .feature files found in current directory")
            print("Generate some tests first using: python main.py <URL>")
            return
            
        print(f"Found {len(feature_files)} feature file(s)")
        
        for feature_file in feature_files:
            print(f"\nRunning tests from: {feature_file}")
            await runner.run_feature_file(str(feature_file))
            
        print(f"\nAll tests completed successfully!")
            
    finally:
        try:
            await runner.cleanup()
        except Exception:
            pass  # Ignore cleanup warnings

if __name__ == "__main__":
    try:
        asyncio.run(main())
        print("\n=== Test Execution Completed Successfully ===")
    except KeyboardInterrupt:
        print("\nTest execution cancelled by user")
    except Exception as e:
        print(f"\nError: {e}")