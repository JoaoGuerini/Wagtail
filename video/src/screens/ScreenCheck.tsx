import React from 'react';
import { AbsoluteFill } from 'remotion';
import { CaregiverListScreen } from './CaregiverListScreen';
import { CaregiverProfileScreen, SealExplanationSheet } from './CaregiverProfileScreen';
import { ChatScreen } from './ChatScreen';
import { RatingScreen } from './RatingScreen';
import { RequestInChatScreen } from './RequestInChatScreen';
import { StayInProgressScreen } from './StayInProgressScreen';

export const heroScreens = {
  'V02-caregiver-list': () => <CaregiverListScreen />,
  'V03-caregiver-profile': () => <CaregiverProfileScreen />,
  'V04-seal-sheet': () => (
    <>
      <CaregiverListScreen visibleCount={2} />
      <SealExplanationSheet progress={1} />
    </>
  ),
  'V05-chat': () => <ChatScreen />,
  'V08-request-in-chat': () => <RequestInChatScreen />,
  'V12-stay-in-progress': () => <StayInProgressScreen />,
  'V13-rating': () => <RatingScreen />,
  'V13a-rating-empty': () => <RatingScreen starFill={[0, 0, 0, 0, 0]} verdictOpacity={0} chipOn={[0, 0, 0, 0, 0, 0]} />,
} as const;

export type HeroScreenName = keyof typeof heroScreens;

export const ScreenCheck: React.FC<{ name: HeroScreenName }> = ({ name }) => {
  const Screen = heroScreens[name];
  return (
    <AbsoluteFill style={{ background: '#E5E5E5' }}>
      <div style={{ position: 'absolute', left: 0, top: 0, width: 393, height: 852 }}>
        <Screen />
      </div>
    </AbsoluteFill>
  );
};
