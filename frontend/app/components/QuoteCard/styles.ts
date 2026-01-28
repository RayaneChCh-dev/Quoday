import { StyleSheet } from 'react-native';

export const styles = StyleSheet.create({
  container: {
    backgroundColor: '#0f0f0f',
    borderRadius: 16,
    padding: 24,
    marginVertical: 12,
    marginHorizontal: 15,
    shadowColor: '#000',
    shadowOffset: {
      width: 0,
      height: 4,
    },
    shadowOpacity: 0.3,
    shadowRadius: 8,
    elevation: 8,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
  },
  contentContainer: {
    flex: 1,
    marginRight: 16,
  },
  quoteText: {
    fontSize: 18,
    fontWeight: '400',
    color: '#e5e7eb',
    lineHeight: 28,
    fontStyle: 'italic',
    letterSpacing: 0.3,
  },
  quoteIcon: {
    fontSize: 32,
    color: '#4b5563',
    marginBottom: 8,
    opacity: 0.6,
  },
  footerContainer: {
    marginTop: 12,
    flexDirection: 'row',
    alignItems: 'center',
  },
  authorSection: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  profileImage: {
    width: 56,
    height: 56,
    borderRadius: 28,
    backgroundColor: '#374151',
    borderWidth: 2,
    borderColor: '#4b5563',
  },
  authorInfo: {
    marginLeft: 12,
  },
  authorName: {
    fontSize: 15,
    fontWeight: '500',
    color: '#d1d5db',
    marginBottom: 2,
  },
  authorPrefix: {
    fontSize: 13,
    color: '#9ca3af',
    marginRight: 4,
  },
  dateText: {
    fontSize: 13,
    color: '#6b7280',
  },
  profileButton: {
    padding: 4,
  },
});
