/**
 * Interface pour les props du composant QuoteCard
 */
export interface QuoteCardProps {
  text: string;
  author: string;
  date: string;
  profileUrl: string;
  onProfilePress?: () => void;
}
