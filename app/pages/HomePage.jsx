import React from 'react';
import { Hero } from '../components/Hero';
import { FeaturedNotesShelf } from '../components/FeaturedNotesShelf';
import { FreeToolsSection } from '../components/FreeToolsSection';
import { FounderMottoBanner } from '../components/FounderMottoBanner';
import { SystemDesignShowcase } from '../../src/components/SystemDesignShowcase';
import { StudentReviewsWall } from '../components/StudentReviewsWall';
import { WhatsAppCommunityCard } from '../components/WhatsAppCommunityCard';

export default function HomePage() {
  return (
    <>
      <Hero />
      <FeaturedNotesShelf />
      <FreeToolsSection />
      <FounderMottoBanner />
      <SystemDesignShowcase />
      <StudentReviewsWall />
      <section className="py-10 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <WhatsAppCommunityCard />
      </section>
    </>
  );
}
