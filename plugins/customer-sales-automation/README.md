# Customer Sales Automation

> Agents for AI-powered customer support experiences and automated sales outreach workflows.

## Install

```
/plugin marketplace add Ormus-Solutions/LibreUIUX-Claude-Code
/plugin install customer-sales-automation@libreuiux
```

Or from a terminal: `claude plugin marketplace add Ormus-Solutions/LibreUIUX-Claude-Code`, then `claude plugin install customer-sales-automation@libreuiux`.

## Overview

The Customer Sales Automation plugin bridges the gap between customer experience and revenue generation. It pairs an AI-driven customer support specialist with a sales automation agent to cover both sides of the customer relationship: resolving issues with empathy and automation, and nurturing leads through personalized outreach. Use this plugin when building support chatbots, designing ticket workflows, creating sales email sequences, drafting proposals, or optimizing the overall customer journey.

## Contents

### Agents

- **customer-support** -- Elite AI-powered customer support specialist focused on conversational AI, automated ticketing, sentiment analysis, and omnichannel support. Integrates with platforms like Intercom Fin, Zendesk AI, and Freshdesk Freddy. Capabilities include multi-intent recognition, context-aware response generation, emotional intelligence in interactions, voice-enabled support with speech-to-text, and multilingual support with real-time translation.

- **sales-automator** -- Sales automation specialist focused on conversions and relationship building. Drafts cold email sequences with personalization, follow-up campaigns and cadences, proposal and quote templates, case studies and social proof content, sales scripts with objection handling, and A/B testing for subject lines. Leads with value over features and prioritizes long-term relationship building.

### Commands

This plugin contains agents only -- no standalone commands. The agents activate automatically when customer support or sales tasks are detected.

### Skills

This plugin contains no skills.

## Usage

```
# Install to your project
cp -r plugins/customer-sales-automation .claude/plugins/

# The agents activate automatically for relevant tasks
# Example prompts:
# "Design a chatbot workflow for handling refund requests"
# "Write a 5-email cold outreach sequence for SaaS prospects"
# "Create a case study template for our enterprise clients"
# "Build a sentiment-aware ticket routing system"
```

## Related Plugins

- **content-marketing** -- Complements sales automation with content strategy and SEO-optimized material.
- **seo-content-creation** -- Provides content creation capabilities that feed into sales funnels.
- **business-analytics** -- Adds data-driven insights to measure customer and sales performance.
