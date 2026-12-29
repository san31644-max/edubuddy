<?php
function is_kaviya_gaming_demo(array $partner): bool
{
    foreach (['full_name', 'referral_code'] as $field) {
        if (preg_replace('/[^a-z0-9]/', '', strtolower($partner[$field] ?? '')) === 'kaviyagaming') {
            return true;
        }
    }
    return false;
}

const KAVIYA_DEMO_REFERRALS = 1266;
